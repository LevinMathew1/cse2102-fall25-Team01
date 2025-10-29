""" Unittest file for main.py """
import unittest
from backend.main import app

class TestMarketplaceAPI(unittest.TestCase):
    """ This class tests different aspects of our Flask system for the Marketplace """

    def setUp(self):
        """ Sets up a Flask Client """
        self.app = app.test_client()
        self.app.testing = True

    def test_home_route(self):
        """ Makes sure the root returns the correct JSON """
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn('message', response.get_json())
        self.assertIn('swagger_url', response.get_json())
        self.assertEqual(response.get_json()['message'], "Marketplace API running with mock data")

    def test_swagger_docs_accessible(self):
        """ Makes sure the Swagger docs are available """
        response = self.app.get('/apidocs/')
        self.assertIn(response.status_code, [200, 302])

    def test_blueprints_registered(self):
        """ Makes sure that the blueprints are registering correctly """
        routes = [rule.rule for rule in app.url_map.iter_rules()]
        self.assertTrue(any('/items' in route for route in routes))
        self.assertTrue(any('/users' in route for route in routes))
        self.assertTrue(any('/messages' in route for route in routes))

if __name__ == '__main__':
    unittest.main()
