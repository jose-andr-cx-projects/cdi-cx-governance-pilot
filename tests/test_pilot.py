import unittest,json
from scripts.pilot import ROOT, render
class PilotTest(unittest.TestCase):
    def test_intent_ids(self):
        items=json.loads((ROOT/'communications/intents.json').read_text())
        self.assertEqual(len({i['id'] for i in items}),len(items))
        for i in items: self.assertIn('NOT FOR CUSTOMER USE',render(i))
    def test_escaping(self):
        self.assertIn('&lt;script&gt;',render(dict(subject='<script>',body='x',next_step='y')))
    def test_fixture_references(self):
        ids={i['id'] for i in json.loads((ROOT/'communications/intents.json').read_text())}
        for f in json.loads((ROOT/'tests/fixtures.json').read_text()): self.assertIn(f['intent'],ids)
