from db import cnx

def find_all():
    cursor = cnx.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Product_Category;")
    categories = cursor.fetchall()
    cursor.close()
    return categories

def find(category_id):
    cursor = cnx.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Product_Category WHERE Category_ID = %s;", (category_id,))
    category = cursor.fetchone()
    cursor.close()
    return category