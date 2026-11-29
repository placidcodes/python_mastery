# input
score = float(input('What is your score from 0-100?: '))

# process: validate and determine grade
if not (0 <= score <= 100):
    print('Error - invalid score')

elif score >= 90:
    print('A - Outstanding')

elif score >= 75:
    print('B - Very Good')

elif score >= 60:
    print('C - Good')

elif score >= 50:
    print('D - Pass')

else:
    print('F - Fail')
