import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

import study


class PlanJson(unittest.TestCase):
    def test_daily_plan(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "progress.json"
            with redirect_stdout(io.StringIO()) as output:
                result = study.main(["plan", "--days", "3", "--minutes", "8",
                                     "--progress", str(path), "--json"])
            self.assertEqual(result, 0)
            rows = json.loads(output.getvalue())
            self.assertEqual([row["day"] for row in rows], [1, 2, 3])
            for row in rows:
                self.assertIn(row["exam"], study.EXAMS)
                self.assertEqual(len(set(row["cards"])), 2)
            self.assertFalse(path.exists())
