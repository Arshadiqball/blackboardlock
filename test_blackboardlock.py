import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import blackboardlock

class BlackboardLockTests(unittest.TestCase):
    def test_other_author_cannot_overwrite_a_lock(self):
        board = blackboardlock.Board()
        board.write("plan", "first", "ada")
        with self.assertRaises(RuntimeError):
            board.write("plan", "second", "grace")
        self.assertEqual(board.entries["plan"]["value"], "first")

    def test_holder_can_rewrite(self):
        board = blackboardlock.Board()
        board.write("plan", "first", "ada")
        board.write("plan", "second", "ada")
        self.assertEqual(board.entries["plan"]["value"], "second")

    def test_unlock_lets_the_next_author_write(self):
        board = blackboardlock.Board()
        board.write("plan", "first", "ada")
        board.unlock("plan", "ada")
        board.write("plan", "second", "grace")
        self.assertEqual(board.entries["plan"]["author"], "grace")

    def test_stranger_cannot_unlock(self):
        board = blackboardlock.Board()
        board.write("plan", "first", "ada")
        with self.assertRaises(RuntimeError):
            board.unlock("plan", "grace")

if __name__ == "__main__":
    unittest.main()
