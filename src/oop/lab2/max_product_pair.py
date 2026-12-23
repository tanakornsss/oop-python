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
    print(product_lists)

    max_num = max(product_lists)
    max_idx = product_lists.index(max_num)

    max_tuple = combinations[max_idx]

    return (max_tuple[0], max_tuple[1])

test_list = [1, 3, 5, 2, 6]
print(max_product_pair(test_list))
