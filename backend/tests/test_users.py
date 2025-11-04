import httpx

def list_users(api):
    r = httpx.get(f"{api}/users", timeout=5.0)
    assert r.status_code in (200,204)
    return r.json() if r.status_code == 200 and r.content else []

def test_register_and_get_user(api_base_url):
    before = list_users(api_base_url)
    r = httpx.post(f"{api_base_url}/users", json={
        "username":"testuser1","email":"user1@example.com","password":"P@ssw0rd!"
    }, timeout=5.0)
    assert r.status_code in (201,200)
    uid = r.json()["id"]
    after = list_users(api_base_url)
    assert len(after) == len(before) + 1

    g = httpx.get(f"{api_base_url}/users/{uid}", timeout=5.0)
    assert g.status_code == 200
    u = g.json()
    assert u["username"] == "testuser1" and u["email"] == "user1@example.com"

def test_login_wrong_password(api_base_url):
    httpx.post(f"{api_base_url}/users", json={
        "username":"sampleuser","email":"sample@example.com","password":"secret123"
    }, timeout=5.0)
    bad = httpx.post(f"{api_base_url}/auth/login", json={"username":"sampleuser","password":"WRONG"}, timeout=5.0)
    assert bad.status_code in (401,400)
