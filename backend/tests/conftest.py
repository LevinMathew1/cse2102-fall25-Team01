import os, time, pytest, httpx
API_BASE = os.getenv("API_BASE_URL", "http://127.0.0.1:5000")

@pytest.fixture(scope="session")
def api_base_url():
    for _ in range(40):
        try:
            if httpx.get(f"{API_BASE}/health", timeout=1.0).status_code < 500: return API_BASE
        except Exception: pass
        try:
            if httpx.get(API_BASE, timeout=1.0).status_code < 500: return API_BASE
        except Exception: pass
        time.sleep(0.25)
    return API_BASE

@pytest.fixture(autouse=True)
def reset_db(api_base_url):
    """Requires POST /test-utils/reset-db (testing-only). If not present, it’s a no-op."""
    try:
        httpx.post(f"{api_base_url}/test-utils/reset-db", timeout=5.0).raise_for_status()
    except Exception:
        pass
    yield
