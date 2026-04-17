import requests


def test_get_posts_returns_array():
    r = requests.get('https://jsonplaceholder.typicode.com/posts')
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert len(data) > 0
    first = data[0]
    for k in ('userId', 'id', 'title', 'body'):
        assert k in first
