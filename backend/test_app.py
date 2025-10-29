import unittest
from main import app
from unittest.mock import patch

class TestMarketplaceAPI(unittest.Testcase):
''' This class tests different aspects of our Flask system for the Marketplace '''

	def setup(self):
		self.app = app.test_client()
		self.app.testing = True

	def test_home_route(self):
	''' Makes sure the root returns the correct JSON '''
		response = self.app.get('/')
		self.assertEqual(response.status_code, 200)
		self.assertIn('message', response.get_json())
		self.assertIn('swagger_url', response.get_json())
		self.assertEqual(data['message'], "Marketplace API running with mock data")

	def test_swagger_docs_accessible(self):
	''' Makes sure the Swagger docs are available '''
		response = self.app.get('/apidocs/')
		self.assertIn(response.status_code, [200, 302])

	def test_blueprints_registered(self):
	''' Makes sure that the blueprints are registering correctly '''
		routes = [rule.rule for rule in app.url_map.iter_rules()]
		self.assertTrue(any('/items' in route for route in routes))
		self.assertTrue(any('/users' in route for route in routes))
		self.assertTrue(any('/messages' in route for route in routes))

	@patch('backend.users.get_all_users')
	def test_get_all_users(self, mock_get_all_users):
	''' This uses mock data and tests GET /users endpoint '''
		mock_get_all_users.return_value = [{"id": 1, "name": "Andrew"}, {"id": 2, "name": "Joshua"}]
		response = self.app.get('/users')
		self.assertEqual(response.status_code, 200)
		self.assertIsInstance(response.get_json(), list)
		self.assertEqual(len(response.get_json()), 2)
		self.assertEqual(response.get_json()[0]['name'], "Andrew")

	@patch('backend.users.create_user')
	def test_create_user(self, mock_create_user):
	''' Makes fake /users endpoints to test POST '''
		mock_create_user.return_value = {"id": 3, "name": "Jessica"}
		response = self.app.post('/users', json = {"name": "Jessica"})
		self.assertEqual(response.status_code, 201)
		self.assertEqual(response.get_json()['name'], "Jessica")
		self.assertIN('id', response.get_json())

if __name__ == '__main__':
	unittest.main()
