from backend.main import app

def test_blueprints_registered_via_url_map():
    routes = [rule.rule for rule in app.url_map.iter_rules()]
    assert any(route.startswith("/items") for route in routes)
    assert any(route.startswith("/users") for route in routes)
    assert any(route.startswith("/messages") for route in routes)
