import csv
import io
import unittest
from main import run

class ProjectTests(unittest.TestCase):
    def test_sample(self):
        rows = list(csv.DictReader(io.StringIO("task,start,duration_min\nDoors,2026-10-01T18:00:00,30\nShow,2026-10-01T18:30:00,60\n")))
        result = run(rows)
        assert result['overlaps']==[]

if __name__ == "__main__":
    unittest.main()
