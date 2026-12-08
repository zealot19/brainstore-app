"""JSON embedded in script elements must not become executable markup."""
import json
from html.parser import HTMLParser

from django.template import Context, Template


class Scripts(HTMLParser):
    def __init__(self):
        super().__init__()
        self.starts = []
        self.content = []

    def handle_starttag(self, tag, attrs):
        if tag == "script":
            self.starts.append(dict(attrs))

    def handle_data(self, data):
        self.content.append(data)


def test_embedded_json_preserves_data_without_injecting_scripts():
    data = {"name": '</script><script>alert("injected")</script>&<b>'}
    rendered = Template('{% load ui %}<script type="application/json">{{ data|jsonattr|safe }}</script>').render(Context({"data": data}))
    parsed = Scripts()
    parsed.feed(rendered)
    assert parsed.starts == [{"type": "application/json"}]
    assert json.loads("".join(parsed.content)) == data
