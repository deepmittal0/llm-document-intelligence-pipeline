import unittest
from review_routing import route
class TestRoute(unittest.TestCase):
    def decision(self,v,c): return route({"x":{"value":v,"confidence":c}})[0]["decision"]
    def test_review(self): self.assertEqual(self.decision(5,.7),"review")
    def test_accept(self): self.assertEqual(self.decision(5,.9),"accept")
    def test_boundary(self): self.assertEqual(self.decision(5,.8),"accept")
    def test_null(self): self.assertEqual(self.decision(None,1),"review")
    def test_empty(self): self.assertEqual(route({}),[])
    def test_invalid(self):
        with self.assertRaises(ValueError): self.decision(5,2)
