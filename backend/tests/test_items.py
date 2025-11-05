import math, httpx, pytest

def list_items(api):
    r = httpx.get(f"{api}/items", timeout=5.0)
    assert r.status_code in (200, 204)
    return r.json() if r.status_code == 200 and r.content else []

def test_create_and_get_item_persists(api_base_url):
    before = list_items(api_base_url)
    r = httpx.post(f"{api_base_url}/items", json={"name":"notebook","price":4.99,"qty":3}, timeout=5.0)
    assert r.status_code == 201
    item_id = r.json()["id"]

    after = list_items(api_base_url)
    assert len(after) == len(before) + 1  # DB state changed

    g = httpx.get(f"{api_base_url}/items/{item_id}", timeout=5.0)
    assert g.status_code == 200
    got = g.json()
    assert got["name"] == "notebook"
    assert math.isclose(got["price"], 4.99, rel_tol=1e-9)
    assert got["qty"] == 3

@pytest.mark.parametrize("payload,statuses", [
    ({"price":1.0,"qty":1}, (400,422)),                 # missing name
    ({"name": "", "price":1.0,"qty":1}, (400,422)),     # empty name
    ({"name":"x","price":-1.0,"qty":1}, (400,422)),     # negative price
    ({"name":"x","price":1.0,"qty":-5}, (400,422)),     # negative qty
    ({"name":"x","price":"free","qty":1}, (400,422)),   # wrong type
])
def test_create_item_boundaries(api_base_url, payload, statuses):
    r = httpx.post(f"{api_base_url}/items", json=payload, timeout=5.0)
    assert r.status_code in statuses

def test_update_item_and_verify(api_base_url):
    cid = httpx.post(f"{api_base_url}/items", json={"name":"pen","price":1.0,"qty":2}, timeout=5.0).json()["id"]
    upd = httpx.put(f"{api_base_url}/items/{cid}", json={"price":2.5,"qty":5}, timeout=5.0)
    assert upd.status_code in (200,204)

    g = httpx.get(f"{api_base_url}/items/{cid}", timeout=5.0)
    assert g.status_code == 200 and g.json()["price"] == 2.5 and g.json()["qty"] == 5

def test_delete_item_removes_from_db(api_base_url):
    cid = httpx.post(f"{api_base_url}/items", json={"name":"eraser","price":0.5,"qty":1}, timeout=5.0).json()["id"]
    d  = httpx.delete(f"{api_base_url}/items/{cid}", timeout=5.0)
    assert d.status_code in (200,204)
    assert httpx.get(f"{api_base_url}/items/{cid}", timeout=5.0).status_code == 404
