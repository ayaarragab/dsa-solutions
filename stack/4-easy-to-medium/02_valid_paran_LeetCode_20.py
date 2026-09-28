def is_right_para(c1, c2):
    comb = c1 + c2
    return comb == "()" or comb == "{}" or comb == "[]"


def is_valid(s):
    if not s:
        return True
    stk = []
    for c in s:
        if c in "([{":
            stk.append(c)
        elif len(stk) and is_right_para(stk[-1], c):
            stk.pop()
        else:
            return False
    return len(stk) == 0

print(is_valid("(()[])")) # T
print(is_valid("{}{((){}[])}")) # T
print(is_valid("((){[])"))# F
print(is_valid("(()])")) # F
print(is_valid("[()[]}"))# F


