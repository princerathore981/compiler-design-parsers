s = input("Enter expression: ") + "$"
i = 0

def E():
    T()
    E1()

def E1():
    global i
    if s[i] == '+':
        i += 1
        T()
        E1()

def T():
    F()
    T1()

def T1():
    global i
    if s[i] == '*':
        i += 1
        F()
        T1()

def F():
    global i
    if s[i].isalpha():
        i += 1
    elif s[i] == '(':
        i += 1
        E()
        if s[i] == ')':
            i += 1
        else:
            raise Exception("Missing )")
    else:
        raise Exception("Invalid expression")

try:
    E()
    if s[i] == '$':
        print("String Accepted")
    else:
        print("String Rejected")
except:
    print("String Rejected")
