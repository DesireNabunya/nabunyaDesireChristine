#write an e commerce system that checks input like sub total,total,dicount and tax to calculate the final prce of final products,tax,include the coupon code for discount.
#    use nested condition to handle different scenarios such as valid/invalid coupon codes 
    
#inputs 



#sub total
#discount
#tax rate

#calculations
#final price=sub total + tax - discount

#logic
#coupon code for discount(nested conditions to check if the coupon code is valid and apply the discount accordingly)
#tax rate based on the location of the customer (nested conditions to check the location and apply the appropriate tax rate)
#discount levels based on the  subtotal amount (nested conditions to check the subtotal and apply the appropriate discount)

# E-Commerce Price Calculator (Uganda)

# Inputs
sub_total = float(input("Enter the subtotal amount (UGX): "))
coupon_code = input("Enter the coupon code (if any): ").strip().upper()
location = input("Enter your location (Kampala, Jinja, Mukono): ").strip().title()

# Valid data
valid_locations = {"Jinja": 8.875, "Kampala": 2.25, "Mukono": 6.25}
valid_coupons = {"SAVE10": 10, "SAVE20": 20, "SAVE30": 30}

# --- Step 1: Coupon Discount ---
if coupon_code in valid_coupons:
    coupon_discount = valid_coupons[coupon_code]
    print(f"Coupon applied! You get a {coupon_discount}% coupon discount.")
else:
    coupon_discount = 0
    if coupon_code == "":
        print("No coupon code entered.")
    else:
        print("Invalid coupon code. No coupon discount applied.")

# --- Step 2: Subtotal-Based Discount (runs for ALL locations) ---
if sub_total >= 100000:
    subtotal_discount = 5
    print("High subtotal bonus: extra 5% discount applied.")
elif sub_total >= 50000:
    subtotal_discount = 2
    print("Mid subtotal bonus: extra 2% discount applied.")
else:
    subtotal_discount = 0
    print("No subtotal-based discount applied.")

# --- Step 3: Total Discount ---
total_discount_percent = coupon_discount + subtotal_discount
print(f"Total discount: {total_discount_percent}%")

# --- Step 4: Tax Rate from Location ---
if location in valid_locations:
    tax_rate = valid_locations[location]
    print(f"Location '{location}' recognized. Tax rate: {tax_rate}%")
else:
    tax_rate = 5.0
    print(f"Location not recognized. Using default tax rate of {tax_rate}%.")

# --- Step 5: Calculations ---
discount_amount = sub_total * (total_discount_percent / 100)
tax_amount = sub_total * (tax_rate / 100)
final_price = sub_total - discount_amount + tax_amount

# --- Step 6: Summary ---
print("\n========== ORDER SUMMARY ==========")
print(f"Subtotal:          UGX {sub_total:,.0f}")
print(f"Discount ({total_discount_percent}%):     UGX -{discount_amount:,.0f}")
print(f"Tax ({tax_rate}%):         UGX +{tax_amount:,.0f}")
print(f"------------------------------------")
print(f"FINAL PRICE:       UGX {final_price:,.0f}")
print("====================================")