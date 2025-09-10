sample_str = "restart"

first_char = sample_str[0]

result = first_char + sample_str[1:].replace(first_char, '$')

print("Modified string:", result)
