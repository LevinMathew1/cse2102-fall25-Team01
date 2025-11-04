import httpx

def mk_user(api, name):
    r = httpx.post(f"{api}/users", json={"username":name,"email":f"{name}@example.com","password":"P@ssw0rd!"}, timeout=5.0)
    assert r.status_code in (200,201)
    return r.json()["id"]

def list_messages(api, user_id=None):
    params = {"user_id": user_id} if user_id else None
    r = httpx.get(f"{api}/messages", params=params, timeout=5.0)
    assert r.status_code in (200,204)
    return r.json() if r.status_code == 200 and r.content else []

def test_send_and_fetch_message_thread(api_base_url):
    s = mk_user(api_base_url, "alice_test")
    rcv = mk_user(api_base_url, "charlie_test")
    before = len(list_messages(api_base_url, user_id=rcv))
    sent = httpx.post(f"{api_base_url}/messages", json={"sender_id":s,"receiver_id":rcv,"body":"hello!"}, timeout=5.0)
    assert sent.status_code == 201
    after = len(list_messages(api_base_url, user_id=rcv))
    assert after == before + 1

def test_send_message_missing_body(api_base_url):
    a = mk_user(api_base_url, "user_a")
    b = mk_user(api_base_url, "user_b")
    r = httpx.post(f"{api_base_url}/messages", json={"sender_id":a,"receiver_id":b}, timeout=5.0)
    assert r.status_code in (400,422)

def test_send_message_invalid_user(api_base_url):
    r = httpx.post(f"{api_base_url}/messages", json={"sender_id":999999,"receiver_id":999998,"body":"x"}, timeout=5.0)
    assert r.status_code in (400,404)
