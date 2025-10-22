import pgzero


a = input('Please enter a string.')

b = ''

l = []
l2 = []

count = 0

c = 0

d = 0


for i in a:
    count += 1
    if i == ' ' or i == '.' or count == len(a):
        if count == len(a) and i != '.':
            b += i
        l.append(b)
        b = ''
    elif i != ' ' and i != '.':
        b += i

print(l)

for i in l:
    if len(i) % 2 == 0:
        e = len(i) // 2
        for j in range(e):
            if i[len(i) - (j + 1)] == i[j]:
                c += 1
        if c == e:
            d += 1
            c = 0
        c = 0


print(d)
