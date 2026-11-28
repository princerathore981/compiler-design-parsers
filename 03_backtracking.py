s = input("Enter string: ")

def S(pos):
    if s[pos:pos+2] == "ab":
        return pos + 2

    if pos < len(s) and s[pos] == 'a':
        result = S(pos + 1)

        if result < len(s) and s[result] == 'b':
            return result + 1

    return -1

result = S(0)

if result == len(s):
    print("String Accepted")
else:
    print("String Rejected")
