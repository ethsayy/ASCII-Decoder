import time
from pathlib import Path

start = time.time()

input_path = Path.cwd() / 'input'
output_path = Path.cwd() / 'output'

key_file = Path.cwd() / 'key.txt'
text_files = input_path.glob('*.txt')

def check_valid_input(file_input):
    validity = True
    with open(file_input, encoding='utf-8') as file:
        for line in file:
            for char in line:
                if char == '-' or ' ':
                    continue
                if not char.isdecimal():
                    validity = False
    return validity

override_key = False
while True:
    answer = input('Do you want to override the key in {}? Y/N\n>> '.format(key_file))
    if answer.lower() == 'y':
        answer = input('Enter numeral key:\n>> ')
        if not answer.removeprefix('-').isdecimal():
            print('Must be a number.')
            exit()
        else:
            key = int(answer)
            break
    if answer.lower() == 'n':
        with open(key_file, encoding='utf-8') as f:
            try:
                key = int(f.read())
                break
            except Exception:
                print(f'{str(key_file)} must be a number')

for file in text_files:
    if check_valid_input(file) == False:
        print(f'{file.name} contains non numerical characters.')
        continue
    name = file.name.removesuffix('.txt') + '_decoded' + '_key' + str(key) + '.txt'

    with open(file, encoding='utf-8') as f:
        contents = f.readlines()
        for i, x in enumerate(contents):
            split_line = x.split(' ')
            for index, num in enumerate(split_line):
                num = int(num)
                try:
                    split_line[index] = chr(num - key)
                except ValueError:
                    print('Key might be wrong, as the ASCII code exceeded with the key.')
                    continue
            contents[i] = ''.join(split_line)
        
        with open(output_path / name, 'w', encoding='utf-8') as f_one:
            f_one.write('\n'.join(contents))

elapsed = (time.time() - start) * 1000
print(f'Finished in {elapsed:.3f} ms')
input()
exit()