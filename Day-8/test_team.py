"""Day 8: unit tests for channel-neutral message handling."""
import unittest
from agents import IncomingMessage,handle_incoming
class FakeAssistant:
    def reply(self,message,session_id): return f"ok:{session_id}:{message}"
class ChannelTests(unittest.TestCase):
    def test_telegram(self):
        x=handle_incoming(IncomingMessage("telegram","u1","hello"),FakeAssistant()); self.assertEqual(x.channel,"telegram"); self.assertIn("telegram:u1",x.text)
    def test_instagram(self):
        x=handle_incoming(IncomingMessage("instagram","u2","హాయ్"),FakeAssistant()); self.assertEqual(x.recipient_id,"u2")
    def test_website(self):
        x=handle_incoming(IncomingMessage("website","u3","hello"),FakeAssistant()); self.assertEqual(x.channel,"website")
    def test_empty_message(self):
        with self.assertRaises(ValueError): handle_incoming(IncomingMessage("telegram","u1"," "),FakeAssistant())
    def test_unknown_channel(self):
        with self.assertRaises(ValueError): handle_incoming(IncomingMessage("sms","u1","hello"),FakeAssistant())
if __name__=="__main__": unittest.main()
