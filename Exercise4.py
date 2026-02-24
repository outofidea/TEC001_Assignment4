def fun(nums: list[int]):

    sum = 0
    for num in nums:
        sum += num
    return sum

    # * or:
    # * return sum(nums)


def main():
    list = [i for i in range(1,100)]

    sum = fun(list)
    print(sum)

main()