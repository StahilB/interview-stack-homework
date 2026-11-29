from stack import Stack


def is_balanced(brackets):
    stack = Stack()
    pairs = {')': '(', ']': '[', '}': '{'}

    for bracket in brackets:
        if bracket in '([{':
            stack.push(bracket)
        elif bracket in pairs:
            if stack.is_empty() or stack.pop() != pairs[bracket]:
                return False
        else:
            return False

    return stack.is_empty()


if __name__ == '__main__':
    brackets = input('Введите последовательность скобок: ')

    if is_balanced(brackets):
        print('Сбалансированно')
    else:
        print('Несбалансированно')
