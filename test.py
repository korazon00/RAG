

n = input()

start = n[0]
end = n[1]
h = int(ord(end) - ord(start))
s = n[2:]

for i in range(int(s)):
    print(start)
    start = chr(ord(start) + h)
