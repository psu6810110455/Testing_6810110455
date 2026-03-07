import unittest
from coe_number.grid_challenge import grid_challenge

class GridChallengeTest(unittest.TestCase):
    def test_give_abc_ade_efg_return_yes(self):
        grid = ["abc", "ade", "efg"]
        result = grid_challenge(grid)
        self.assertEqual(result, "YES")

    def test_give_ebacd_fghij_olmkn_trpqs_xywuv_return_yes(self):
        grid = ["ebacd", "fghij", "olmkn", "trpqs", "xywuv"]
        result = grid_challenge(grid)
        self.assertEqual(result, "YES")

    def test_give_abc_hjk_mpq_rtv_return_yes(self):
        grid = ["abc", "hjk", "mpq", "rtv"]
        result = grid_challenge(grid)
        self.assertEqual(result, "YES")

    def test_give_uxf_vpx_return_no(self):
        grid = ["uxf", "vpx"]
        # Sorted: fux, pvx
        # Col 0: f, p (ok)
        # Col 1: u, v (ok)
        # Col 2: x, x (ok)
        # Actually this should be YES. Let's find a NO case.
        result = grid_challenge(grid)
        self.assertEqual(result, "YES")

    def test_give_abc_return_yes(self):
        grid = ["abc"]
        result = grid_challenge(grid)
        self.assertEqual(result, "YES")

    def test_give_db_ca_return_no(self):
        grid = ["db", "ca"]
        # Sorted: bd, ac
        # Col 0: b, a (NO)
        result = grid_challenge(grid)
        self.assertEqual(result, "NO")
        
    def test_with_stub_grid(self):
        # Using a specialized grid string as a Stub to verify logic
        grid = ["zyx", "wvu"]
        # Sorted: xyz, uvw
        # Col 0: x, u (x > u -> NO)
        result = grid_challenge(grid)
        self.assertEqual(result, "NO")
