db_return = {
    "cust_name" : 'Susan James',
    'email' : "sjames@bigcompany.com",
    'phone': "212-555-1235",
    'title': 'VP Technical Services',
    'num_users': 25000,
}

print("Customer Contact Information")
print("============================")
print(f"Customer Name: {db_return['cust_name']}")
print(f"Title: {db_return['title']}")
print(f"Email: {db_return['email']}")
print(f"Phone: {db_return['phone']}")
print(f"Company has approx. {db_return['num_users']} staff.")