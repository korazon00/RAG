

# n = input()

# start = n[0]
# end = n[1]
# h = int(ord(end) - ord(start))
# s = n[2:]

# for i in range(int(s)):
#     # print(start)
#     start = chr(ord(start) + h)
import random

j = 0
l = 0
for _ in range(10000):
    examples = ["sabt", "jm3a"]
    ch = random.choice(examples)
    if ch is examples[0]:
        l += 1
    else:
        j += 1

print(f"sabt: {l}, jm3a: {j}")