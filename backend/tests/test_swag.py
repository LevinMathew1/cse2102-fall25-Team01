import httpx

def test_health(api_base_url):
    r = httpx.get(f"{api_base_url}/health", timeout=3.0)
    assert r.status_code == 200
    assert r.json().get("ok") in (True, 1, "ok")

def test_root_contract(api_base_url):
    r = httpx.get(f"{api_base_url}/", timeout=3.0)
    assert r.status_code == 200
    body = r.json()
    assert "message" in body and "swagger_url" in body

def test_swagger_accessible(api_base_url):
    for p in ("/apidocs/", "/docs", "/swagger"):
        resp = httpx.get(f"{api_base_url}{p}", timeout=3.0, follow_redirects=False)
        if resp.status_code in (200, 302):
            return
    assert False, "Swagger not reachable at /apidocs/ | /docs | /swagger"
