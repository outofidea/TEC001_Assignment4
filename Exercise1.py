nums = []

while True:
    inp = input("Input number: ").strip()
    if len(inp) == 0:
        break
    else:
        nums.append(int(inp))

nums.sort(reverse=True)

print(nums[:5])