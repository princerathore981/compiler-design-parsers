def precedence(op):
    if op in ['+', '-']:
        return 1
    if op in ['*', '/']:
        return 2
    return 0

def apply(a, b, op):
    if op == '+':
        return a + b
    if op == '-':
        return a - b
    if op == '*':
        return a * b
    if op == '/':
        return a / b

def evaluate(expression):
    values = []
    operators = []

    i = 0

    while i < len(expression):
        if expression[i].isdigit():
            num = 0
            while i < len(expression) and expression[i].isdigit():
                num = num * 10 + int(expression[i])
                i += 1
            values.append(num)
            continue

        elif expression[i] == '(':
            operators.append('(')

        elif expression[i] == ')':
            while operators and operators[-1] != '(':
                b = values.pop()
                a = values.pop()
                op = operators.pop()
                values.append(apply(a, b, op))
            operators.pop()

        else:
            while (operators and operators[-1] != '(' and
                   precedence(operators[-1]) >= precedence(expression[i])):
                b = values.pop()
                a = values.pop()
                op = operators.pop()
                values.append(apply(a, b, op))

            operators.append(expression[i])

        i += 1

    while operators:
        b = values.pop()
        a = values.pop()
        op = operators.pop()
        values.append(apply(a, b, op))

    return values[0]

exp = input("Enter expression: ")
print("Result:", evaluate(exp))
