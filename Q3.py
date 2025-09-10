def replace_not_poor(s):
    not_index = s.find('not')
    poor_index = s.find('poor')

    if not_index != -1 and poor_index != -1 and poor_index > not_index:
        
        s = s[:not_index] + 'good' + s[poor_index+4:] 
    return s

sample_str = 'The lyrics is not that poor!'

result = replace_not_poor(sample_str)
print("Resulting string:", result)
