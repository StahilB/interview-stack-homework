import unittest

from main import is_balanced


class BracketsTest(unittest.TestCase):
    def test_balanced(self):
        examples = (
            '(((([{}]))))',
            '[([])((([[[]]])))]{()}',
            '{{[()]}}',
            '()',
            '[]{}()',
            '',
        )
        for brackets in examples:
            with self.subTest(brackets=brackets):
                self.assertTrue(is_balanced(brackets))

    def test_unbalanced(self):
        examples = (
            '}{}',
            '{{[(])]}}',
            '[[{())}]',
            '(',
            '(()',
            '())',
            '([)]',
            '][',
            '()text',
        )
        for brackets in examples:
            with self.subTest(brackets=brackets):
                self.assertFalse(is_balanced(brackets))


if __name__ == '__main__':
    unittest.main()
