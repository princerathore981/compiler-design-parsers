s = input("Enter expression: ") + "$"
stack = []

while True:
    if s[0] != '$':
        stack.append(s[0])
        s = s[1:]
        print("Shift:", stack)
    else:
        text = ''.join(stack)

        if text.endswith('i'):
            stack.pop()
            stack.append('E')
            print("Reduce: E -> i")

        elif text.endswith("E+E"):
            stack[-3:] = ['E']
            print("Reduce: E -> E+E")

        elif text.endswith("E*E"):
            stack[-3:] = ['E']
            print("Reduce: E -> E*E")

        elif text.endswith("(E)"):
            stack[-3:] = ['E']
            print("Reduce: E -> (E)")

        else:
            break

        if stack == ['E'] and s == '$':
            break

if stack == ['E'] and s == '$':
    print("String Accepted")
else:
    print("String Rejected")
