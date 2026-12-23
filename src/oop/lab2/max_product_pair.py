def max_product_pair(num: list[int]):
    max_product = None
    best_pair = (-1, -1)

    for i in range(len(num)):
        for j in range(i + 1, len(num)):
            product = num[i] * num[j]
            pair = tuple(sorted((num[i], num[j])))
            if (max_product is None or product > max_product
                    or (product == max_product and pair < best_pair)):
                max_product = product
                best_pair = pair

    return best_pair

print(max_product_pair([1,3,-1,-3]))
