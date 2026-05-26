import unittest
import json
import os
import tempfile

import app as app_module
from app import app


class TestApp(unittest.TestCase):

    def setUp(self):
        # Create a temporary file for the database
        self.db_fd, self.db_path = tempfile.mkstemp()

        # Override the DATA_FILE in the app module
        app_module.DATA_FILE = self.db_path

        # Configure app for testing
        app.config['TESTING'] = True
        self.client = app.test_client()

        # Write initial empty JSON array to the temp file
        with open(self.db_path, 'w') as f:
            json.dump([], f)

    def tearDown(self):
        # Close and remove the temporary file
        os.close(self.db_fd)
        os.unlink(self.db_path)

    def test_get_all_courses_empty(self):
        response = self.client.get('/api/courses')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(data['success'])
        self.assertEqual(data['count'], 0)
        self.assertEqual(data['courses'], [])

    def test_add_course(self):
        new_course = {
            'name': 'Python Basics',
            'description': 'Learn Python from scratch',
            'target_date': '2026-12-31',
            'status': 'Not Started'
        }
        response = self.client.post('/api/courses', json=new_course)
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertTrue(data['success'])
        self.assertEqual(data['course']['name'], 'Python Basics')
        self.assertIn('id', data['course'])

    def test_get_course_not_found(self):
        response = self.client.get('/api/courses/999')
        self.assertEqual(response.status_code, 404)

    def test_add_and_get_course(self):
        new_course = {
            'name': 'Java Basics',
            'description': 'Learn Java',
            'target_date': '2027-01-01',
            'status': 'In Progress'
        }
        post_resp = self.client.post('/api/courses', json=new_course)
        course_id = json.loads(post_resp.data)['course']['id']

        get_resp = self.client.get(f'/api/courses/{course_id}')
        self.assertEqual(get_resp.status_code, 200)
        data = json.loads(get_resp.data)
        self.assertEqual(data['course']['name'], 'Java Basics')

    def test_update_course(self):
        new_course = {
            'name': 'C++ Basics',
            'description': 'Learn C++',
            'target_date': '2027-02-01',
            'status': 'Not Started'
        }
        post_resp = self.client.post('/api/courses', json=new_course)
        course_id = json.loads(post_resp.data)['course']['id']

        update_data = {
            'status': 'Completed'
        }
        put_resp = self.client.put(
            f'/api/courses/{course_id}', json=update_data)
        self.assertEqual(put_resp.status_code, 200)
        data = json.loads(put_resp.data)
        self.assertEqual(data['course']['status'], 'Completed')
        self.assertEqual(data['course']['name'], 'C++ Basics')

    def test_delete_course(self):
        new_course = {
            'name': 'Ruby Basics',
            'description': 'Learn Ruby',
            'target_date': '2027-03-01',
            'status': 'Not Started'
        }
        post_resp = self.client.post('/api/courses', json=new_course)
        course_id = json.loads(post_resp.data)['course']['id']

        del_resp = self.client.delete(f'/api/courses/{course_id}')
        self.assertEqual(del_resp.status_code, 200)

        get_resp = self.client.get(f'/api/courses/{course_id}')
        self.assertEqual(get_resp.status_code, 404)


if __name__ == '__main__':
    unittest.main()
