import unittest
from api.engine import backtest
class EngineTests(unittest.TestCase):
 def test_flat(self):
  rows=[dict(date=str(i),open=100,close=100) for i in range(30)]
  self.assertEqual(backtest(rows)['ending'],100000)
 def test_rising(self):
  rows=[dict(date=str(i),open=100+i,close=101+i) for i in range(40)]
  r=backtest(rows);self.assertGreater(r['ending'],100000);self.assertEqual(r['trades'][0]['date'],'20')
 def test_invalid(self):
  with self.assertRaises(ValueError):backtest([],fast=20,slow=5)
