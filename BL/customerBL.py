from db import cnx

def find_all():
    cursor = cnx.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Customer;")
    customers = cursor.fetchall()
    cursor.close() 
    return customers

def find(customer_id):
    cursor = cnx.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Customer WHERE Customer_ID = %s;", (customer_id,))
    customer = cursor.fetchone()
    cursor.close()
    return customer

def find_by_name(name):
    cursor = cnx.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Customer WHERE Name = %s;", (name,))
    customer = cursor.fetchone()
    cursor.close()
    return customer