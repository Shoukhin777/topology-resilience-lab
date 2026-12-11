# Created and owned by Shoukhin.
import unittest
from tool import analyze
def link(i,a,b,c=1,d="zone-a"):
    return dict(id=i,a=a,b=b,cost=c,domain=d)
N=["a","b","c","d"]
L=[link("ab","a","b"),link("bd","b","d"),link("ac","a","c",2,"zone-b"),link("cd","c","d",2,"zone-b")]
def run(s=None,links=L,source="a",destination="d"):
    return analyze(N,links,source,destination,[] if s is None else s)
class Tests(unittest.TestCase):
    def test_shortest(self):
        self.assertEqual(run()["baseline"]["links"],["ab","bd"])
    def test_domain(self):
        r=run([{"id":"loss","failed_domains":["zone-a"]}])["scenarios"][0]
        self.assertEqual((r["nodes"],r["cost_increase"]),(["a","c","d"],2))
    def test_disconnect(self):
        r=run([{"id":"loss","failed_nodes":["b","c"]}])["scenarios"][0]
        self.assertFalse(r["reachable"])
        self.assertIsNone(r["cost_increase"])
    def test_endpoint_loss(self):
        self.assertFalse(run([{"id":"loss","failed_nodes":["a"]}])["scenarios"][0]["reachable"])
    def test_parallel_tie(self):
        r=run(links=[link("z","a","d"),link("a","a","d")])
        self.assertEqual(r["baseline"]["links"],["a"])
    def test_same_endpoint(self):
        self.assertEqual(run(destination="a")["baseline"]["cost"],0)
    def test_order_independence(self):
        self.assertEqual(run(links=list(reversed(L))),run())
    def test_invalid(self):
        for links in (L+[L[0]], [link("x","a","b",0)],[link("x","a","missing")]):
            with self.assertRaises(ValueError): run(links=links)
        with self.assertRaises(ValueError): run([{"id":"x","failed_domains":["missing"]}])
        with self.assertRaises(ValueError): run(source="missing")
