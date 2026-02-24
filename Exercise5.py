def rm_odd(nums: list[int]) -> list[int]:
    even_nums = []
    for num in nums:
        if num % 2 == 0:
            even_nums.append(num)
    return even_nums


def main():
    nums = [i for i in range(100)]
    evens = rm_odd(nums)

    print(f"Original list: {nums}")
    print(f"Removed odds list: {evens}")


main()  # * Totally didnt forgot to call main() (and wondering why it didnt run)
