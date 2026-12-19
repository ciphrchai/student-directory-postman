import os
import tempfile
import unittest

import db
import app as app_module


class StudentApiTests(unittest.TestCase):
    def setUp(self):
        handle, path = tempfile.mkstemp(suffix=".db")
        os.close(handle)
        os.unlink(path)
        db.DB_PATH = path
        db.init_db()
        app_module.app.config.update(TESTING=True)
        self.client = app_module.app.test_client()

    def tearDown(self):
        os.unlink(db.DB_PATH)

    def test_filter_students_by_branch(self):
        response = self.client.get("/api/students?branch=CSE")
        body = response.get_json()
        self.assertEqual(response.status_code, 200)
        self.assertTrue(body["data"])
        self.assertTrue(all(student["branch"] == "CSE" for student in body["data"]))

    def test_update_saves_semester(self):
        response = self.client.put(
            "/api/students/1",
            json={"branch": "ISE", "semester": 5},
        )
        body = response.get_json()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(body["data"]["branch"], "ISE")
        self.assertEqual(body["data"]["semester"], 5)

    def test_delete_missing_student_returns_404(self):
        response = self.client.delete("/api/students/99999")
        body = response.get_json()
        self.assertEqual(response.status_code, 404)
        self.assertIsNone(body["data"])
        self.assertTrue(body["error"])

    def test_duplicate_usn_returns_409(self):
        response = self.client.post(
            "/api/students",
            json={"name": "Copy", "usn": "4SF23CS001", "branch": "CSE", "semester": 3},
        )
        body = response.get_json()
        self.assertEqual(response.status_code, 409)
        self.assertEqual(body["error"], "USN already exists")


if __name__ == "__main__":
    unittest.main()
