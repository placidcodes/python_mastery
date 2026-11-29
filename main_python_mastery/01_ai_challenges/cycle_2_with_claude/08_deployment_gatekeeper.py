branch_name = input('Please enter a branch name: ').lower().strip()
total_test_runs = int(input('Enter the total number of test runs: '))
tests_passed = int(input('Enter the number of tests that have passed: '))
code_coverage = float(input('Enter the code coverage percentage: '))
reviewer_approved = input('Has a reviewer approved the change? (yes/no): ').lower().strip() == 'yes'

# input validation
if branch_name == '':
    print('Error: Branch name is empty or only has spaces.')

elif total_test_runs <= 0:
    print('Error: Total tests must be above zero, so no pass rate can be calculated.')

elif tests_passed > total_test_runs:
    print('Error: Number of passed tests exceeds total tests.')

elif tests_passed < 0:
    print('Error: Tests passed cannot be negative.')

elif code_coverage < 0 or code_coverage > 100:
    print('Error: Coverage is outside 0 - 100%.')

else:
    # Target environment
    if branch_name == 'main':
        target_environment = 'production'

    elif branch_name.startswith('release'):
        target_environment = 'staging'

    else: # branch name is something else
        target_environment = 'preview'

    # requirements
    pass_rate = tests_passed / total_test_runs * 100

    if target_environment == 'production':
        min_pass_rate = 100
        min_coverage = 80

    elif target_environment == 'staging':
        min_pass_rate = 95
        min_coverage = 70

    else: # target environment = preview (the last valid option)
        min_pass_rate = 80
        min_coverage = 50

    # issue count checks
    issue_count = 0

    if target_environment == 'production' and not reviewer_approved:
        issue_count += 1
        print('Reviewer approval is required.')

    if pass_rate < min_pass_rate:
        issue_count += 1
        print(f'Pass rate {round(pass_rate, 1)}% is below the required {min_pass_rate}%.')

    if code_coverage < min_coverage:
        issue_count += 1
        print(f'Code coverage {code_coverage}% is below the required {min_coverage}%.')

    # report and verdict
    if issue_count == 0:
        print(f'Deployment to {target_environment}: approved.')

    else:
        print(f'Deployment to {target_environment}: blocked by {issue_count} issue(s).')