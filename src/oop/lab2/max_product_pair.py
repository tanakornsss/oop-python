def factorial(n: int) -> int:
    if n <= 0:
        return 1

    product = 1
    for i in range(1, n + 1):
        product *= i

    return product

# def ncr(n: int, r: int) -> int:
#     # n! / r!(n - r)!
#     # Ex. 10! / 2!(10 - 2)!
# 
# def iterate_ncr(nums: list[int]) -> list[tuple[int, int]]:
#     cnt = len(nums)
#     combinations = []
# 
#     return combinations
# 
# def max_product_pair(nums: list[int]) -> tuple[int, int]:
