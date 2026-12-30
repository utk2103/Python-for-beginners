
import unittest

from scripts.sudoku_solver import is_valid, solve_sudoku


class TestSudokuSolver(unittest.TestCase):

    def setUp(self):
        self.puzzle = [
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3],
            [4, 0, 0, 8, 0, 3, 0, 0, 1],
            [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0],
            [0, 0, 0, 4, 1, 9, 0, 0, 5],
            [0, 0, 0, 0, 8, 0, 0, 7, 9]
        ]

    def test_solve_sudoku(self):
        self.assertTrue(solve_sudoku(self.puzzle))
        self.assertEqual(self.puzzle[0], [5, 3, 4, 6, 7, 8, 9, 1, 2])

    def test_valid_number(self):
        self.assertTrue(is_valid(self.puzzle, 0, 2, 4))

    def test_invalid_number(self):
        self.assertFalse(is_valid(self.puzzle, 0, 2, 5))


if __name__ == "__main__":
    unittest.main()

