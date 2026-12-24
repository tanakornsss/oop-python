def delete_minus(x):
    # Reverse search
    for i in range(len(x) - 1, -1, -1):
        # In case of data type is list
        if isinstance(x[i], list):
            for j in range(len(x[i]) - 1, -1, -1):
                # If data type is int or float
                if isinstance(x[i][j], (int, float)) and x[i][j] < 0:
                    x[i].pop(j)
            # Pop unused array
            if len(x[i]) == 0:
                x.pop(i)

        # Singular number (not list)
        elif isinstance(x[i], (int, float)) and x[i] < 0:
                x.pop(i)

    return x
