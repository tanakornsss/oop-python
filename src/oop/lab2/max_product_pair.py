def max_product_pair(nums: list[int]) -> tuple[int, int]:
    cnt = len(nums)
    combinations = []

    for i in range(cnt):
        for j in range(cnt):

            if i == j:
                continue

            num_tuple = (nums[i], nums[j], nums[i] * nums[j])
            combinations.append(num_tuple)


    product_lists = [c[2] for c in combinations]
    print(combinations)

    curr_max = 0
    max_idxs = []

    for i, n in enumerate(product_lists):
        if curr_max is None or n > curr_max:
            curr_max = n
            max_idxs = [i]
        elif n == curr_max:
            max_idxs.append(i)

    max_tuples

    max_tuple = combinations[max_idx]

    return (max_tuple[0], max_tuple[1])

test_list = [-10, -3, 1, 2]
print(max_product_pair(test_list))
