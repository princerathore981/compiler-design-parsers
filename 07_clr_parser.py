# CLR Parser

# Grammar:
# 1. S -> CC
# 2. C -> cC
# 3. C -> d

ACTION = {
    0: {'c': 's3', 'd': 's4'},
    1: {'$': 'acc'},
    2: {'c': 's6', 'd': 's7'},
    3: {'c': 's3', 'd': 's4'},
    4: {'c': 'r3', 'd': 'r3'},
    5: {'$': 'r1'},
    6: {'c': 's6', 'd': 's7', '$': 'r2'},
    7: {'$': 'r3'},
    8: {'c': 'r2', 'd': 'r2'},
    9: {'$': 'r2'}
}

GOTO = {
    0: {'S': 1, 'C': 2},
    2: {'C': 5},
    3: {'C': 8},
    6: {'C': 9}
}

productions = {
    1: ('S', 2),
    2: ('C', 2),
    3: ('C', 1)
}

def parse(string):
    stack = [0]
    string += '$'
    i = 0

    while True:
        state = stack[-1]
        symbol = string[i]

        action = ACTION.get(state, {}).get(symbol)

        if action is None:
            print("String Rejected")
            return

        if action == 'acc':
            print("String Accepted")
            return

        elif action[0] == 's':
            stack.append(symbol)
            stack.append(int(action[1:]))
            i += 1
            print("Shift")

        elif action[0] == 'r':
            rule = int(action[1:])
            lhs, length = productions[rule]

            for _ in range(2 * length):
                stack.pop()

            state = stack[-1]
            stack.append(lhs)
            stack.append(GOTO[state][lhs])

            print("Reduce:", lhs)

s = input("Enter string: ")
parse(s)
