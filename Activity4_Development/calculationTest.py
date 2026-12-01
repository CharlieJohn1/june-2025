            return False
def stringVerity(inputString, whatStringShouldBe1, whatStringShouldBe2):
    if inputString.lower() == whatStringShouldBe1 or inputString.lower() == whatStringShouldBe2:
        return True
    else:
        return False
name = input('Name: ')
age = input('Age: ')
ageV = numVerity(age, 10, 6)
while ageV == False:
    age = input('Error! the age you entered is invalid. Please try again.\nAge: ')
    ageV = numVerity(age, 10, 6)
ageV = int(age)
age = ageV
qType = input('Type of question (addition or subtraction): ')
qTypeV = stringVerity(qType, 'addition', 'subtraction')
while qTypeV == False:
    qType = input('Error! the question type you input is invalid. Please try again.\nType of question (addition or subtraction): ')
    qTypeV = stringVerity(qType, 'addition', 'subtraction')
answersRight = 0
for i in range(5):
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    if qType.lower() == 'addition':
        answer = num1 + num2
        guess = input('Question ' + str(i + 1) + ': ' + str(num1) + ' + ' + str(num2) + ' = ')
    elif qType.lower() == 'subtraction':
        answer = num1 - num2
        while answer < 0:
            num1 = random.randint(1, 10)
            num2 = random.randint(1, 10)
            answer = num1 - num2
        guess = input('Question ' + str(i + 1) + ': ' + str(num1) + ' - ' + str(num2) + ' = ')
    if int(guess) == answer:
        answersRight += 1
        print('Correct. ')
    else:
        print('Incorrect. ')
print('Name: ' + name + '\nAge: ' + str(age) + '\nAnswers Correct: ' + str(answersRight) + '/5')
