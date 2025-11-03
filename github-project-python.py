print("=== User Contact Collector ===\n")

n = int(input("How many users do you want to add? "))
users = []

for i in range(n):
    print(f"\nEnter details for User {i+1}:")
    username = input("Enter username: ")
    
    while True:
        mobile = input("Enter mobile number: ")
        if mobile.isdigit() and len(mobile) == 10:
            break
        else:
            print("❌ Invalid number! Please enter a 10-digit number.")
    
    user = {"username": username, "mobile": mobile}
    users.append(user)

print("\n✅ All users added successfully!\n")

print("=== User Details ===")
print(f"{'No.':<5}{'Username':<20}{'Mobile Number':<15}")
print("-" * 40)

for i, user in enumerate(users, start=1):
    print(f"{i:<5}{user['username']:<20}{user['mobile']:<15}")

print("\n👋 Thank you for using the program!")
