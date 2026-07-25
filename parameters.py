def create_profile(role, status, username):
    return f'{username}, {role}, {status}'
print(create_profile(role='Manager', status='Active', username='Mdz'))
