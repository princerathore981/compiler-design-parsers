table = {
    'E': {'i': 'TQ', '(': 'TQ'},
    'Q': {'+': '+TQ', ')': '', '$': ''},
    'T': {'i': 'FR', '(': 'FR'},
    'R': {'+': '', '*': '*FR', ')': '', '$': ''},
    'F': {'i': 'i', '(': '(E)'}
}

stack = ['$', 'E']
inp = input("Enter string: ") + '$'
i = 0

while stack:
    top = stack.pop()
    current = inp[i]

    if top == current:
        i += 1
    elif top in table:
        if current in table[top]:
            production = table[top][current]
            for symbol in reversed(production):
                stack.append(symbol)
        else:
            print("String Rejected")
            break
    else:
        print("String Rejected")
        break
else:
    if i == len(inp):
        print("String Accepted")
    else:
        print("String Rejected")
