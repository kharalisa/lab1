def f(n):
    if n==1:
        return 1
    if n>1:
        return f(n-1)-2*g(n-1)
def g(n):
    if n==1:
        return 1
    if n>1:
        return f(n-1)+g(n-1)+n
print(g(36))
a = g(36)
s = 0
while a > 0:
    s = a%10 + s
    a = a//10
print(s)
