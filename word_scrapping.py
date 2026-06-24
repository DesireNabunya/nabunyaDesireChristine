import csv
import os
from functools import reduce


#  CSV LOADING & PARSING


def load_csv(filename): 
    """
    Load the CSV file and parse it into a list of dictionaries.
    
    Args:
        filename (str): Path to CSV file
        
    Returns:
        list: List of dictionaries with keys: Name, Email, Age, City, Purchase_Amount
    """
    users = []
    with open(filename, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            row['Age'] = int(row['Age'])
            row['Purchase_Amount'] = float(row['Purchase_Amount'])
            users.append(row)
    return users



#  FILTER & MAP (Lambda Functions)


def filter_high_spenders(users):
    """
    Filter users using filter() and lambda.
    Criteria: Age > 30 AND Purchase_Amount > $100
    
    Args:
        users (list): List of user dictionaries
        
    Returns:
        list: Filtered users matching both criteria
    """
    filtered = list(filter(
        lambda user: user['Age'] > 30 and user['Purchase_Amount'] > 100,
        users
    ))
    return filtered


def map_emails(users):
    """
    Extract email addresses using map() and lambda.
    
    Args:
        users (list): List of user dictionaries
        
    Returns:
        list: List of email strings
    """
    emails = list(map(lambda user: user['Email'], users))
    return emails



# LIST COMPREHENSION


def new_york_users_comprehension(users):
    """
    Extract New York users and format as "Name: Age" using list comprehension.
    
    Args:
        users (list): List of user dictionaries
        
    Returns:
        list: List of "Name: Age" strings for New York users
    """
    ny_users = [f"{user['Name']}: {user['Age']}" for user in users if user['City'] == 'New York']
    return ny_users



#  REDUCE & SORTING


def calculate_total_purchases(users):
    """
    Calculate total purchase amount using functools.reduce().
    
    Args:
        users (list): List of user dictionaries
        
    Returns:
        float: Total of all purchases, rounded to 2 decimal places
    """
    if not users:
        return 0.0
    
    total = reduce(
        lambda acc, user: acc + user['Purchase_Amount'],
        users,
        0
    )
    return round(total, 2)


def get_top_5_oldest_users(users):
    """
    Sort users by age (descending) and return top 5 oldest.
    
    Args:
        users (list): List of user dictionaries
        
    Returns:
        list: Top 5 oldest users
    """
    sorted_users = sorted(users, key=lambda user: user['Age'], reverse=True)
    return sorted_users[:5]



#  INTEGRATION & FORMATTING


def format_results(users, high_spenders_emails, ny_users, total_purchases, oldest_users):
    """
    Format and display all results in a professional manner.
    
    Args:
        users (list): All users
        high_spenders_emails (list): Filtered emails
        ny_users (list): New York users formatted
        total_purchases (float): Total purchase amount
        oldest_users (list): Top 5 oldest users
    """
    print("\n" + "=" * 80)
    print(" " * 20 + "LIST-PROCESSOR WEB SCRAPER - RESULTS")
    print("=" * 80)
    
    # Dataset Overview
    print(f"\n DATASET OVERVIEW:")
    print(f"   Total users loaded: {len(users)}")
    print(f"   Total purchase amount (all users): ${total_purchases:,.2f}")
    
    # Filtered Results (Age > 30 AND Purchase > $100)
    print(f"\n FILTERED RESULTS (Age > 30 AND Purchase_Amount > $100):")
    print(f"   Users matching criteria: {len(high_spenders_emails)}")
    if high_spenders_emails:
        print(f"   Sample emails (first 5):")
        for email in high_spenders_emails[:5]:
            print(f"        {email}")
        if len(high_spenders_emails) > 5:
            print(f"      ... and {len(high_spenders_emails) - 5} more emails")
    
    # New York Users
    print(f"\n NEW YORK USERS (Name: Age format):")
    print(f"   Users in New York: {len(ny_users)}")
    if ny_users:
        print(f"   Users (showing first 10):")
        for user in ny_users[:10]:
            print(f"      {user}")
        if len(ny_users) > 10:
            print(f"      ... and {len(ny_users) - 10} more users")
    
    # Top 5 Oldest Users
    print(f"\n TOP 5 OLDEST USERS:")
    for i, user in enumerate(oldest_users, 1):
        print(f"   {i}. {user['Name']:<15} | Age: {user['Age']:<3} | Email: {user['Email']}")
    
    print("\n" + "=" * 80 + "\n")


def main():
    """
    Main execution function - orchestrates all 5 team functions.
    """
    print("\n Starting List-Processor Web Scraper...\n")
    
   
    csv_path = os.path.join(os.path.dirname(__file__), 'user_data.csv')
    users = load_csv(csv_path)
    print(f"   ✓ Loaded {len(users)} user records\n")
    
   
    high_spenders = filter_high_spenders(users)
    print(f"   ✓ Found {len(high_spenders)} matching users\n")
    
  
    high_spenders_emails = map_emails(high_spenders)
    print(f"   ✓ Extracted {len(high_spenders_emails)} email addresses\n")
    
   
    ny_users = new_york_users_comprehension(users)
    print(f"   ✓ Found {len(ny_users)} New York users\n")
    
   
    total_purchases = calculate_total_purchases(users)
    print(f"   ✓ Total: ${total_purchases:,.2f}\n")
    
    
   
    oldest_users = get_top_5_oldest_users(users)
    print(f"   ✓ Retrieved top 5 oldest users\n")
    
    #  Format and display results
   
    format_results(users, high_spenders_emails, ny_users, total_purchases, oldest_users)


if __name__ == '__main__':
    main()