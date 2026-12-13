import importlib.util
import json
from pathlib import Path
from threading import Thread
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import pytest


def helper():
    path = Path(__file__).resolve().parents[3] / 'tools' / 'print-helper' / 'print_helper.py'
    spec = importlib.util.spec_from_file_location('brainstore_print_helper', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def agent(tmp_path):
    module = helper()
    printed = []
    server = module.make_server(port=0, token='paired-token', origins={'http://localhost:8001'},
                                state_path=tmp_path/'jobs.sqlite3',
                                printers=lambda: ['Label Printer'],
                                spool=lambda printer, html: printed.append((printer, html)))
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f'http://127.0.0.1:{server.server_port}', printed
    server.shutdown()
    server.server_close()
    thread.join(timeout=2)


def call(agent, path, body=None, origin='http://localhost:8001', token='paired-token'):
    url, printed = agent
    headers = {'Origin':origin, 'X-Print-Token':token, 'Content-Type':'application/json'}
    request = Request(url+path, data=json.dumps(body).encode() if body is not None else None, headers=headers)
    try:
        with urlopen(request, timeout=3) as response:
            return response.status, json.load(response)
    except HTTPError as error:
        return error.code, json.load(error)


def test_pairing_and_origin_required_before_exposing_printers(agent):
    assert call(agent, '/printers', token='wrong')[0] == 403
    assert call(agent, '/printers', origin='https://untrusted.example')[0] == 403
    assert call(agent, '/printers') == (200, {'printers':['Label Printer']})


def test_duplicate_job_prints_once_and_cannot_change_payload(agent):
    job = {'job_id':'job-1', 'printer':'Label Printer','html':'<p>Receipt</p>'}
    assert call(agent, '/print', job)[0] == 200
    assert call(agent, '/print', job)[1]['printed'] is True
    assert agent[1] == [('Label Printer','<p>Receipt</p>')]
    assert call(agent, '/print', {**job,'html':'different'})[0] == 409
    assert call(agent, '/print', {**job,'job_id':'job-2','printer':'Unknown'})[0] == 400
    assert len(agent[1]) == 1


def test_render_failure_is_not_retried_implicitly(tmp_path):
    module = helper()
    def fail(printer, html):
        raise RuntimeError('Printer unavailable')
    store = module.JobStore(tmp_path/'jobs.sqlite3')
    with pytest.raises(RuntimeError):
        store.submit('job-x','Printer','receipt',fail)
    with pytest.raises(module.JobConflict):
        store.submit('job-x','Printer','receipt',lambda p,h: pytest.fail('must not retry'))


def test_renderer_isolates_untrusted_document_resources():
    module = helper()
    html = module.isolated_html('''<html><head><base href="file:///etc/"><meta http-equiv="refresh" content="0;url=http://127.0.0.1/action"></head><body onload="fetch('/action')"><script>fetch('http://127.0.0.1/action')</script><iframe src="file:///etc/passwd"></iframe><img src="http://127.0.0.1/action"><img src="data:image/png;base64,AAA"><style>p{color:red}</style><p>Receipt</p></body></html>''')
    assert "default-src &#x27;none&#x27;" in html
    assert "img-src data:" in html
    assert '127.0.0.1' not in html
    assert 'file:' not in html
    assert 'fetch(' not in html
    assert 'onload="' not in html
    assert '<iframe' not in html
    assert '<meta http-equiv="refresh"' not in html
    assert 'data:image/png;base64,AAA' in html
    assert '<p>Receipt</p>' in html
    assert '<style>p{color:red}</style>' in html


def test_helper_retains_custom_layout_thermal_dimensions():
    module=helper()
    html=module.isolated_html('<body data-layout-width="80" data-layout-auto="1" data-layout-margin="3"><main class="html-document">Label</main></body>')
    assert 'data-layout-width="80"' in html and 'data-layout-margin="3"' in html
    assert 'data-layout-auto="1"' in html
    assert 'layoutWidth' in module.THERMAL_LAYOUT


def test_helper_preserves_document_semantic_layout_groups():
    source='<article><section><h5>Title</h5><u>Underlined</u></section><aside><figure><figcaption>QR</figcaption></figure></aside><footer>Footer</footer></article>'
    assert source in helper().isolated_html(source)
