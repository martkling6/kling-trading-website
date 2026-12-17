import unittest
from datetime import date,datetime
from zoneinfo import ZoneInfo
from weekly_schedule_v12 import choose,upcoming,batches
class QA(unittest.TestCase):
    def test_calendar(self):
        self.assertEqual(upcoming(date(2026,12,25)),date(2026,12,28))
        self.assertEqual(upcoming(date(2027,1,1)),date(2027,1,4))
    def test_reserved(self):
        h={"records":[{"topic":str(i),"date":"2026-12-2"+str(i),"state":"scheduled"} for i in range(1,6)]}
        self.assertEqual(choose(date(2026,12,18),h,"scheduled"),(date(2026,12,21),"already_reserved"))
        self.assertEqual(choose(date(2026,12,18),h,"test"),(date(2026,12,28),"produce"))
        with self.assertRaises(ValueError):choose(date(2026,12,18),{"records":h["records"][:2]},"scheduled")
    def test_dst(self):
        tz=ZoneInfo("Europe/Berlin")
        self.assertEqual(datetime(2027,1,8,8,tzinfo=tz).utcoffset().total_seconds(),3600)
        self.assertEqual(datetime(2027,7,9,8,tzinfo=tz).utcoffset().total_seconds(),7200)
    def test_duplicates(self):
        row={"id":"same","production_week":"2026-12-28"}
        with self.assertRaises(ValueError):batches([row,row])
        with self.assertRaises(ValueError):batches([row])
