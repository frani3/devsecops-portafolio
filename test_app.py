from app import app

def test_hello_responde_200():
    client = app.test_client()
    resp = client.get('/hello?name=TEST')
    assert resp.status_code == 200
    assert b'Hello, FALLO!' in resp.data
