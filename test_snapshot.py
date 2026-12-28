import unittest
from data import snapshot,INDICATORS
from report import report
class Checks(unittest.TestCase):
    def setUp(self):
        self.df=snapshot()
    def test_shape(self):
        self.assertEqual(len(self.df),630)
        self.assertEqual(self.df.value.count(),548)
    def test_gaps(self):
        self.assertEqual(self.df.value.isna().sum(),82)
        self.assertEqual(set(self.df.source_updated),{"2026-12-16"})
    def test_common(self):
        d=self.df[self.df.code==INDICATORS["health_spend_per_cap"]].pivot(index="year",columns="iso",values="value")
        self.assertTrue(d.loc[2024].isna().all())
        self.assertEqual(d.dropna().index.max(),2023)
        self.assertAlmostEqual(d.loc[2023,"KEN"],84.959,places=3)
    def test_exports(self):
        for k,d in self.df.groupby('code'):
            self.assertEqual(len(d),45)
            self.assertTrue(report(d).startswith(b'%PDF'))
    def test_selection(self):
        from streamlit.testing.v1 import AppTest
        a=AppTest.from_file('app.py').run(timeout=20)
        self.assertFalse(a.exception)
        self.assertEqual(len(a.metric),3)
        a.slider[0].set_value((2024,2024)).run()
        self.assertFalse(a.exception)
        self.assertFalse(a.metric)
        a.multiselect[0].set_value([]).run()
        self.assertTrue(a.info)
