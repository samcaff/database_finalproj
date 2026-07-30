from db import cnx

def find_all():
    cursor = cnx.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Product;")
    products = cursor.fetchall()
    cursor.close()
    return products

def find(product_id):
    cursor = cnx.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Product WHERE Product_ID = %s;", (product_id,))
    product = cursor.fetchone()
    cursor.close()
    return product

def  add_product(name, price, stock, category_id):
    if(not name or not price or not stock or not category_id):
        raise ValueError("All fields are required.")
    cursor = cnx.cursor()
    cursor.execute("INSERT INTO Product (Name, Price, Stock, Category_ID) VALUES (%s, %s, %s, %s);", (name, price, stock, category_id))
    cnx.commit()
    cursor.close()
