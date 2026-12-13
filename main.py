import primelist

left = int(input())
right = int(input())

r = primelist.prime_list(left, right)

for n in r:
    print(n)
