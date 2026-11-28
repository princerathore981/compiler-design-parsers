# SLR Parser

# Grammar:
# 1. S -> CC
# 2. C -> cC
# 3. C -> d

ACTION = {
    0: {'c': 's3', 'd': 's4'},
    1: {'$': 'acc'},
    2: {'c': 's3', 'd': 's4'},
    3: {'c': 's3', 'd': 's4'},
    4: {'c': 'r3', 'd': 'r3', '$': 'r3'},
    5: {'$': 'r1'},
    6: {'$': 'r3'},
    7: {'c': 'r2', 'd': 'r2', '$': 'r2'}
}

GOTO = {
    0: {'S': 1, 'C': 2},
    2: {'C': 5},
    3: {'C': 7}
}

# Productions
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
