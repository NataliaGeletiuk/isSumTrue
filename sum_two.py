
def isSumTwo(numbers: list[int], sum: int):
    set_numbers = set(numbers)
    for number in numbers:
        needed_number = sum - number
        if needed_number in set_numbers:
            return True

        set_numbers.add(number)
    return False

print(isSumTwo([3, 1, 8, 5], 48))
print(isSumTwo([3, 1, 8, 5], 9))
