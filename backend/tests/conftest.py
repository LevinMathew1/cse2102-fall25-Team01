import os, time, pytest, httpx
API_BASE = os.getenv("API_BASE_URL", "http://127.0.0.1:5000")

@pytest.fixture(scope="session")
def api_base_url():
    for _ in range(40):
        for path in ("/health", "/"):
            try:
                r = httpx.get(f"{API_BASE}{path}", timeout=1.0)
                if r.status_code < 500:
                    return API_BASE
            except Exception:
                pass
        time.sleep(0.25)
    pytest.fail(f"API not reachable at {API_BASE} (check server startup/port).", pytrace=False)
