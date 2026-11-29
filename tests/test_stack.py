import unittest

from stack import Stack


class StackTest(unittest.TestCase):
    def test_empty_stack(self):
        stack = Stack()
        self.assertTrue(stack.is_empty())
        self.assertEqual(stack.size(), 0)

    def test_push(self):
        stack = Stack()
        self.assertIsNone(stack.push('first'))
        stack.push('second')
        self.assertFalse(stack.is_empty())
        self.assertEqual(stack.size(), 2)

    def test_pop(self):
        stack = Stack()
        stack.push(1)
        stack.push(2)
        stack.push(3)

        self.assertEqual(stack.pop(), 3)
        self.assertEqual(stack.pop(), 2)
        self.assertEqual(stack.pop(), 1)
        self.assertTrue(stack.is_empty())

    def test_peek(self):
        stack = Stack()
        stack.push('a')
        stack.push('b')

        self.assertEqual(stack.peek(), 'b')
        self.assertEqual(stack.peek(), 'b')
        self.assertEqual(stack.size(), 2)

    def test_pop_empty_stack(self):
        with self.assertRaises(IndexError):
            Stack().pop()

    def test_peek_empty_stack(self):
        with self.assertRaises(IndexError):
            Stack().peek()


if __name__ == '__main__':
    unittest.main()
