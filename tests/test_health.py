def test_root(client):
    r = client.get("/")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_root_head(client):
    r = client.head("/")
    assert r.status_code == 200
    assert r.content == b""


def test_health_head(client):
    r = client.head("/health")
    assert r.status_code == 200
    assert r.content == b""
