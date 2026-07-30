import db
import os
import BL.categoryBL as categoryBL
import BL.staffBL as staffBL
import BL.purchaseBL as purchaseBL
import BL.productBL as productBL
import BL.customerBL as customerBL

if __name__ == '__main__':
    print('Welcome to Sam\'s E-Commerce System! Please choose your role.')
    print('1. Customer\n2. Staff')
    role = input('-> ')

    # if user is a customer
    if role == '1':
        print('Welcome, Customer! Please enter your name to login')
        username = input('-> ')
        user_account = None
        while(user_account is None):
            user_account = customerBL.find_by_name(username)
            if user_account is None:
                print('No account found with that name. Please re-enter your name.')
                username = input('-> ')
        print('Account found for', user_account['Name'])
        while True:
            print('What would you like to do?')
            print('1. View all products\n2. View my past purchases\n3. Make a purchase\n4. Exit')
            choice = input('-> ')
            match(choice):
                case '1':
                    products = productBL.find_all()
                    for product in products:
                        category = categoryBL.find(product['Category_ID'])
                        print('\nProduct ID:', 
                            product['Product_ID'], 
                            '\nName:', product['Name'], 
                            '\nPrice:', product['Price'],
                            '\nStock:', product['Stock'],
                            '\nProduct Category:', category['Name'],'\n')
                case '2':
                    purchases = purchaseBL.find_all()
                    user_purchases = [purchase for purchase in purchases if purchase['Customer_ID'] == user_account['Customer_ID']]
                    if len(user_purchases) == 0:
                        print('You have no prior purchases.')
                    else:
                        for purchase in user_purchases:
                            product = productBL.find(purchase['Product_ID'])
                            print('\nPurchase ID:', 
                                purchase['Purchase_ID'], 
                                '\nProduct Name:', product['Name'], 
                                '\nQuantity:', purchase['Quantity'],
                                '\nTotal Price:', purchase['Total_Price'],
                                '\nPurchase Date:', purchase['Purchase_Date'],'\n')
                case '3':
                    print('Enter the Product ID of the item you wish to purchase:')
                    product_id = input('-> ')
                    product = productBL.find(product_id)
                    if product is None:
                        print('No product found with that ID.')
                    else:
                        print('Enter the quantity you wish to purchase:')
                        quantity = int(input('-> '))
                        if quantity > product['Stock']:
                            print('Not enough stock available. Please try again later.')
                        else:
                            purchaseBL.make_purchase(user_account['Customer_ID'], product_id, quantity)
                            print('Purchase successful! Thank you for shopping with us.')
                case '4':
                    print('Thank you for vising Sam\'s E-Commerce System! Goodbye!')
                    exit()
    # if the user is a staff member                
    if role == '2':
        print('Welcome, Staff! Please enter your name to login')
        username = input('-> ')
        user_account = None
        while(user_account is None):
            user_account = staffBL.find_by_name(username)
            if user_account is None:
                print('No staff account found with that name. Please re-enter your name.')
                username = input('-> ')
        print('Account found for', user_account['Name'])
        while True:
            print('What would you like to do?')
            print('1. View all products\n2. View all customers\n3. View all purchases\n4. View all product categories\n5. View company database\n6. Add a new product\n7. Exit')
            choice = input('-> ')
            match(choice):
                case '1':
                    products = productBL.find_all()
                    for product in products:
                        category = categoryBL.find(product['Category_ID'])
                        print('\nProduct ID:', 
                            product['Product_ID'], 
                            '\nName:', product['Name'], 
                            '\nPrice:', product['Price'],
                            '\nStock:', product['Stock'],
                            '\nProduct Category:', category['Name'],'\n')
                case '2':
                    customers = customerBL.find_all()
                    for customer in customers:
                        print('\nCustomer ID:', 
                            customer['Customer_ID'], 
                            '\nName:', customer['Name'],'\n')
                case '3':
                    purchases = purchaseBL.find_all()
                    for purchase in purchases:
                        product = productBL.find(purchase['Product_ID'])
                        customer = customerBL.find(purchase['Customer_ID'])
                        print('\nPurchase ID:', 
                            purchase['Purchase_ID'], 
                            '\nCustomer Name:', customer['Name'], 
                            '\nProduct Name:', product['Name'],
                            '\nQuantity:', purchase['Quantity'],
                            '\nTotal Price:', purchase['Total_Price'],
                            '\nPurchase Date:', purchase['Purchase_Date'],'\n')
                case '4':
                    categories = categoryBL.find_all()
                    for category in categories:
                        print('\nCategory ID:', 
                            category['Category_ID'], 
                            '\nName:', category['Name'],'\n')
                case '5':
                    all_staff = staffBL.find_all()
                    for staff in all_staff:
                        category = categoryBL.find(staff['Category_ID']) if staff['Category_ID'] else None
                        if staff['Staff_ID'] == user_account['Staff_ID']:
                            print('\nStaff ID:', 
                                staff['Staff_ID'], 
                                '\nName: You',
                                '\nRole:', staff['Role'],
                                '\n''Product Category:', category['Name'] if category else 'N/A','\n')
                        else:
                            print('\nStaff ID:', 
                                staff['Staff_ID'], 
                                '\nName:', staff['Name'],
                                '\nRole:', staff['Role'],'\n')
                case '6':
                    try:
                        print('Enter the name of the new product:')
                        name = input('-> ')
                        print('Enter the price of the new product:')
                        price = float(input('-> '))
                        print('Enter the stock quantity of the new product:')
                        stock = int(input('-> '))
                        print('Enter the category ID of the new product:')
                        category_id = int(input('-> '))
                        productBL.add_product(name, price, stock, category_id)
                        print('New product added successfully!')
                    except ValueError as e: 
                        print('Error:', e)
                case '7':
                    print('Thank you for vising Sam\'s E-Commerce System! Goodbye!')
                    exit()