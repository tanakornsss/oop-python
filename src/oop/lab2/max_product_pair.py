def max_product_pair(nums: list[int]) -> tuple[int, int] | None:
    cnt = len(nums)

    if cnt < 2:
        return None

    combinations = []

    for i in range(cnt):
        for j in range(cnt):

            if i == j:
                continue

            num_tuple = (nums[i], nums[j], nums[i] * nums[j])
            combinations.append(num_tuple)


    product_lists = [c[2] for c in combinations]
    # print(combinations)

    curr_max = 0
    max_idxs = []

    for i, n in enumerate(product_lists):
        if curr_max is None or n > curr_max:
            curr_max = n
            max_idxs = [i]
        elif n == curr_max:
            max_idxs.append(i)

    max_tuples = [combinations[i] for i in max_idxs]

    # print(max_tuples)

    # Return only the first two elements (a, b) where a <= b
    return next((t[:2] for t in max_tuples if t[0] <= t[1]), None)

test_list = [-10, -3, 1, 2]
print(max_product_pair(test_list))
