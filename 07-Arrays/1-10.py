###
# Prints test statistics
#
test_results = [
<<<<<<< HEAD
   False, True, False, True, True,
   True, True, False, True, True,
   False, True, True, True, False
=======
   'False', 'True', 'False', 'True', 'True',
   'True', 'True', 'False', 'True', 'True',
   'False', 'True', 'True', 'True', 'False'
>>>>>>> 4c055f3feebfaf09a24f9e641c861fd7df7a89bf
]

# calculates the number of test questions
question_number = len(test_results)

# calculates the number of correct answers
correct_answers = 0
for answer in test_results:
   if answer == True:
      correct_answers += 1

# calculates the number of incorrect answers
inccorect_answers = 0
for answer in test_results:
   if answer == False:
      inccorect_answers += 1

# calculates the percentage of correct answers
procent = (correct_answers / question_number) * 100

print('TEST STATISTICS')
print('===============')
print('Number of questions:', question_number)
print('Number of correct answers:', correct_answers)
print('number of inccorect answers:', inccorect_answers)
print(f'procent: {procent:.2f}%')
