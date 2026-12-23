"""QA-LOCAL-20261223-A DEF-015: licence/privilege answers are computed once per request, never across requests."""
from apps.iam.services import privileges as P


def test_memo_is_per_request_and_cleared_by_invalidation():
    calls = []
    compute = lambda: calls.append(1) or {'x'}
    assert P._memoized('k', compute) == {'x'} and P._memoized('k', compute) == {'x'}
    assert len(calls) == 2  # outside a request nothing is kept
    with P.request_memo():
        P._memoized('k', compute)
        P._memoized('k', compute)
        assert len(calls) == 3
        P.invalidate(None)  # a rights or licence change inside the request is seen at once
        P._memoized('k', compute)
        assert len(calls) == 4
    with P.request_memo():
        P._memoized('k', compute)
    assert len(calls) == 5  # the next request recomputes
