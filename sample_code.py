def find_max(numbers):

    if not numbers:

        return None

    maximum = numbers[0]

    for number in numbers:

        if number > maximum:

            maximum = number

    return maximum


values = [10, 25, 7, 42, 18]

result = find_max(values)

print("Maximum number:", result)