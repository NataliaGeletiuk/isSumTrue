def max_negative_repr(numbers:list[int]):
    number_set = set(numbers)
    candidates = set()

    for number in numbers:
        if number > 0 and -number in number_set:
            candidates.add(number)

    if candidates:
        return max(candidates)

    return -1

