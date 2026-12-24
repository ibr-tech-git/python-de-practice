users = [
    {"id": 1, "email": "amit@gmail.com"},
    {"id": 2, "email": "AMIT@gmail.com"},
    {"id": 3, "email": "neha@gmail.com"},
    {"id": 4, "email": "raj@gmail.com"},
    {"id": 5, "email": "raj@gmail.com"},
]

unique_users = []
valid_users = []

for user in users:
    email = user["email"].lower()
    if email not in unique_users:
        unique_users.append(email)
        valid_users.append(user)

# print(unique_users)
print(20 * "-", "uniques_user_list", 20 * "-")
for i in valid_users:
    print(i)
    
