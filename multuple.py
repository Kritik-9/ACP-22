def multiply_tuple(numbers):
    product = 1
    for num in numbers:
        product *= num
    return product
multuple = (2, 3, 4, 5, 6, 7)
res = multiply_tuple(multuple)
print(f"The product of the tuple {multuple} is: {res}.")