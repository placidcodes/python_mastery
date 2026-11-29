customer_message = input('Enter your message: ').lower().strip()
customer_plan = input('Free, Pro, or Enterprise plan?: ').lower().strip()
hours_received = float(input('Hours since message was received: '))
available_plans = ('pro', 'free', 'enterprise')
is_outage = 'outage' in customer_message

# input validation
if customer_message == '':
    print('Error - Message is empty or contains only spaces.')

elif customer_plan not in available_plans:
    print('Error - Plan is not Free, Pro, or Enterprise.')

elif hours_received < 0:
    print('Error - Hours is negative.')

else:
    # department branch (outage goes to Engineering)
    if is_outage:
        department = 'Engineering'

    elif 'refund' in customer_message or 'invoice' in customer_message:
        department = 'Billing'

    elif 'password' in customer_message or 'login' in customer_message:
        department = 'Account Security'

    elif 'bug' in customer_message or 'error' in customer_message:
        department = 'Technical Support'

    else:
        department = 'General Enquiries'

    # priority branch
    if is_outage:
        priority = 'Critical'

    elif customer_plan == 'enterprise':
        priority = 'High'

    elif customer_plan == 'pro' and hours_received >= 24:
        priority = 'High'

    elif customer_plan == 'pro':
        priority = 'Medium'

    elif customer_plan == 'free' and hours_received >= 48:
        priority = 'Medium'

    elif customer_plan == 'free':
        priority = 'Low'

    print(f'Route to: {department} | Priority: {priority}')