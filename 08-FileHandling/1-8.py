def read_from_file(name):
   with open(name) as file:
      content = file.read()
   return content

file_content = read_from_file('pets.txt')
word_count = len(file_content)
print(file_content)
print('words in text:', word_count)