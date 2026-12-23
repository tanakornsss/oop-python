def max_product_pair(nums: list[int]) -> tuple[int, int]:
    cnt = len(nums)
    combinations = []

    for i in range(cnt):
        for j in range(cnt):

            if i == j:
                continue

            num_tuple = (nums[i], nums[j])
            combinations.append(num_tuple)

    print(combinations)


    return (0, 0)

test_list = [1, 3, 5, 2, 6]
max_product_pair(test_list)
