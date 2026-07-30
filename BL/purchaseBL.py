from datetime import datetime
from BL import productBL
from db import cnx

def find_all():
    cursor = cnx.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Purchase;")
    purchases = cursor.fetchall()
    cursor.close()
    return purchases

def find(purchase_id):
    cursor = cnx.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Purchase WHERE Purchase_ID = %s;", (purchase_id,))
    purchase = cursor.fetchone()
    cursor.close()
    return purchase

def make_purchase(customer_id, product_id, quantity):
    total_price = productBL.find(product_id)['Price'] * quantity
    cursor = cnx.cursor()
    cursor.execute("INSERT INTO Purchase (Customer_ID, Product_ID, Purchase_Date, Total_Price, Quantity) VALUES (%s, %s, NOW(), %s, %s);", (customer_id, product_id, total_price, quantity))
    cnx.commit()
    cursor.close()