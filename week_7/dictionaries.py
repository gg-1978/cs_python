
# List = [] ordered and changeable
# Set = {} unoredered and immutabel. Can add/remove though. No duplicates.
# Tuple = () ordred and unchangeable. Dupliuctes OK.

contacts = {
    'Bob': 'ilovebunnies@gmail.com',
    'Wendy': 'ilovebirds@gmail.com',
    'Cecelia': 'ilovecats@hotmail.com',
    'Wendy': 'ilovemanybirds@gmail.com'
}

# print(contacts['Wendy'])

# contacts['Alex'] = 'coolalex@gmail,com'
# print(contacts)
# contacts.pop('Wendy')
# print(contacts)

for key in contacts.keys():
    if key == 'Alex':
        print('Alex is in my contacts')

for value in contacts.values():
    if value == 'ilovemanybirds@gmail.com':
        print('Contact:', key, 'Email:', value)



# print(contacts[0])

