print('-----Dictonary--List-----')
company = {
    'names': ['amy', 'ben', 'chad'],
    'ids': [1, 2, 3],
    'depts': ['HR', 'SALES', 'IT'],
    'salaries': [91000, 72000, 45000]
}
print(f"Company details: {company}")
print('---------')
for category in company:
    print(f'Categories : {category}')
print('---------')
for category, details in company.items():
    print(f"Category: {category}")
    print(f"Details: {details}")
print('----------')
for category, details in company.items():
    print(f"Category: {category}")
    for detail in details:
        print(f"{category} : {detail}")
print('---------')
for category, details in company.items():
    # print(f"Category: {category}")
    print(f"{category} : {details[1]}")
print('---------')
for category, details in company.items():
    print(f"{category} : {details[-2]}")
print('---------')
print(f"{company['depts']}")
print('---------')
for dept in company['depts']:
    print(f"Departments : {dept}")
print('---------')
for name in company['names']:
    print(f"name : {name}")
