from db import cnx

def find_all():
    cursor = cnx.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Staff;")
    staff = cursor.fetchall()
    cursor.close()
    return staff

def find(staff_id):
    cursor = cnx.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Staff WHERE Staff_ID = %s;", (staff_id,))
    staff = cursor.fetchone()
    cursor.close()
    return staff

def find_by_name(name):
    cursor = cnx.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Staff WHERE Name = %s;", (name,))
    staff = cursor.fetchone()
    cursor.close()
    return staff