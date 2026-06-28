import os
import tempfile
import unittest
from unittest.mock import patch

import student_management as sm


class StudentManagementTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        self.original_csv = sm.CSV_FILE
        self.original_json = sm.JSON_FILE
        self.original_log = sm.LOG_FILE

        sm.CSV_FILE = os.path.join(self.temp_dir.name, "student.csv")
        sm.JSON_FILE = os.path.join(self.temp_dir.name, "students.json")
        sm.LOG_FILE = os.path.join(self.temp_dir.name, "student_system.log")

    def tearDown(self):
        sm.CSV_FILE = self.original_csv
        sm.JSON_FILE = self.original_json
        sm.LOG_FILE = self.original_log

    def test_add_student_handles_rows_missing_reg_no(self):
        malformed_students = [{"name": "bad row", "course": "x", "year": "1"}]

        with patch.object(sm, "read_csv", return_value=malformed_students):
            with patch("builtins.input", side_effect=[
                "24/U/9999",
                "Nabunya Desire",
                "BSc Computer Science",
                "4",
                "Address",
                "Contact",
                "Day",
            ]):
                sm.add_student()

        saved_students = sm.read_csv()
        self.assertEqual(len(saved_students), 1)
        self.assertEqual(saved_students[0]["reg_no"], "24/U/9999")


if __name__ == "__main__":
    unittest.main()
