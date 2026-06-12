#implement log in system  for e commerce platform that checks users credentials and in the system there are three types of users ,admin,customers,and cashiers,each user has his different access levels .admin can access all feautures 
#customers can only access the shopping features and cashiers can only access the billing features. use nested conditions to check the user type and grant access accordingly.

#inputs 
#user_name
#password
#email
#user role
#phone number

# simple database of users with their credentials and roles to validate the log in process.
#stored_usernames=["admin","customer1","cashier1"]
#stored_passwords={"admin":"adminpass","customer1":"custpass","cashier1":"cashpass"}
#stored_roles={"admin":"admin","customer1":"customer","cashier1":"cashier"}

#customers logic and dashboard for customers to access shopping features
 #list of few products with their prices and a shopping cart to add products and calculate total price

#cashiers logic and dashboard for cashiers to access billing features
 #products with their prices and a billing system to calculate the total price including tax and discounts
#admin logic and dashboard for admin to access all features
    #manage users, products, and view sales reports.

user_name=input("Please enter your username: ")
password=input("Please enter your password: ")


stored_usernames=["admin","customer1","cashier1"]
stored_passwords={"admin":"adminpassword","customer1":"custpassword","cashier1":"cashpassword"}
stored_roles={"admin":"admin","customer1":"customer","cashier1":"cashier"}

if user_name in stored_usernames:
    if password == stored_passwords[user_name]:
        user_role = stored_roles[user_name]
        print(f"Login accepted. Welcome {user_role}!")
        if user_role == "admin":
            print("Access granted to all features.")
            # Admin dashboard logic here
        elif user_role == "customer":
            print("Access granted to shopping features.")
            # Customer dashboard logic here
        elif user_role == "cashier":
            print("Access granted to billing features.")
            # Cashier dashboard logic here
    else:
        print("Login not accepted: Incorrect password")
