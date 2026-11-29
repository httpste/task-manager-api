import tempfile
import unittest
from pathlib import Path
from app import operate
class TaskTests(unittest.TestCase):
    def test_lifecycle(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp)/'test.db'
            self.assertEqual(operate(db,'POST','/tasks',{'title':'Study'})[0],201)
            self.assertEqual(operate(db,'PATCH','/tasks/1')[0],200)
            self.assertEqual(operate(db,'GET','/tasks')[1][0]['done'],1)
            self.assertEqual(operate(db,'POST','/tasks',{'title':''})[0],400)
