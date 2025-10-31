import unittest
from unittest.mock import patch, Mock
import requests

def get_employees():
    response = requests.get("https://api.example.com/employees")
    if response.status_code != 200:
        raise Exception("Failed to retrieve employees")
    employees = response.json()
    return sorted(employees, key=lambda x: x["id"])


class TestEmployeeRepository(unittest.TestCase):

    @patch('requests.get')
    def test_successful_retrieval_and_sorting(self, mock_get):
        mock_data = [
            {"id": 3, "name": "Alice", "position": "Developer"},
            {"id": 1, "name": "Bob", "position": "Manager"},
            {"id": 2, "name": "Charlie", "position": "Designer"}
        ]

        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = mock_data
        mock_get.return_value = mock_response

        result = get_employees()

        expected = [
            {"id": 1, "name": "Bob", "position": "Manager"},
            {"id": 2, "name": "Charlie", "position": "Designer"},
            {"id": 3, "name": "Alice", "position": "Developer"},
        ]
        self.assertEqual(result, expected)

    @patch('requests.get')
    def test_error_handling(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 500
        mock_get.return_value = mock_response

        with self.assertRaises(Exception) as context:
            get_employees()
        self.assertIn("Failed to retrieve employees", str(context.exception))

    @patch('requests.get')
    def test_sorted_by_id_correctly(self, mock_get):
        unsorted_data = [
            {"id": 5, "name": "Eve", "position": "QA"},
            {"id": 2, "name": "Charlie", "position": "Designer"},
            {"id": 4, "name": "Dan", "position": "Support"}
        ]

        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = unsorted_data
        mock_get.return_value = mock_response

        result = get_employees()
        ids = [emp['id'] for emp in result]
        self.assertEqual(ids, sorted(ids))


if __name__ == '__main__':
    unittest.main()
