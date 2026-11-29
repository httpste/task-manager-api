import unittest
from app import payload
class ChatTests(unittest.TestCase):
    def test_history_limit(self):
        messages = [{'role':'user','content':str(i)} for i in range(20)]
        result = payload('demo',messages)
        self.assertEqual(len(result['messages']),13)
        self.assertEqual(result['messages'][1]['content'],'8')
