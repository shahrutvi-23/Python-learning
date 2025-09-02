empty_tuple = ()
single_element_tuple = (5,)
mixed_tuple = (1, "hello", 3.14, True,"hellow")
nested_tuple = (1, (2, 3), [4, 5])

# Accessing tuple elements
# print(mixed_tuple[1])     # Output: 'hello'
# print(nested_tuple[1][0]) # Output: 2

# Tuple unpacking

boy, girl = mixed_tuple
print(boy)  # 1
print(girl)  # True
print(5)