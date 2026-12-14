import unittest
from pathlib import Path
from history import read, assess, osm
EX=Path(__file__).resolve().parents[1]/'examples'

class Check(unittest.TestCase):
    def setUp(self):
        self.doc=read(EX/'demo.json')
        self.shot=self.doc['shots'][0]
    def test_demo(self):
        self.assertEqual(assess(self.doc),72)
        with self.assertRaises(ValueError):assess(self.doc,True)
    def test_duration(self):
        self.shot['seconds']=600
        self.assertEqual(assess(self.doc),14400)
    def test_wrong_ship(self):
        ship=self.shot['features'][1]
        ship.update(kind='ship',period=[1600,1700])
        with self.assertRaisesRegex(ValueError,'period'):assess(self.doc)
    def test_osm(self):
        doc=osm(EX/'fixture.osm',2020)
        self.assertEqual(assess(doc),144)
        self.assertAlmostEqual(doc['shots'][0]['features'][0]['points'][1][0],13.84,places=1)
        doc['shots'][0]['year']=1666
        with self.assertRaisesRegex(ValueError,'snapshot'):assess(doc)
    def test_late_map(self):
        doc=read(EX/'london.json')
        self.assertEqual(assess(doc),240)
        with self.assertRaises(ValueError):assess(doc,True)
        doc['shots'][0]['year']=1676
        with self.assertRaisesRegex(ValueError,'date mismatch'):assess(doc)
    def test_missing_claim(self):
        self.shot['features'][0]['certainty']='documented'
        with self.assertRaisesRegex(ValueError,'missing evidence'):assess(self.doc)
    def test_fractional_frame(self):
        self.shot['seconds']=1.01
        with self.assertRaises(ValueError):assess(self.doc)

