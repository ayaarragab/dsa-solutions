def reverse_number(num):
  if num % 10 == num:
    return
  stack = []
  rev_num = 0
  multip = 1
  while num:
    d = num % 10
    num //= 10
    stack.append(d)
  while stack:
    rev_num += stack.pop() * multip
    multip *= 10
  return rev_num

print(reverse_number(123450000))   # 54321