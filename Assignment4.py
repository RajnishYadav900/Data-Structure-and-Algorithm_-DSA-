def evaluate_postfix(expression):
    stack = []
    operators = ['+', '-', '*', '/']

    tokens = expression.split()

    for token in tokens:
        if token not in operators:
            stack.append(float(token))
        else:
            b = stack.pop()
            a = stack.pop()

            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                stack.append(a / b)

    return stack.pop()


# User input
postfix = input("Enter postfix expression (space separated): ")

result = evaluate_postfix(postfix)
print("Result:", result)
