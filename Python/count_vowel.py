sentence = "Learning Python is fun!"
count = 0
vowels = 'aeiou'
for i in sentence.lower():
    if i in vowels:
        count += 1
print(f'Number of vowels are: ',count)