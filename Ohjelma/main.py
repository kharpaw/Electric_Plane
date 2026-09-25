from database import mysql_connection

connection = mysql_connection()


def random_airport(airport_number=1):
    cursor = connection.cursor(dictionary=True)
    sql = "SELECT ident, name, latitude_deg, longitude_deg FROM airport ORDER BY RAND() LIMIT %s"
    cursor.execute(sql, (airport_number,))
    tulos = cursor.fetchall()  
    cursor.close()
    return tulos
    

airports = random_airport(1)

for k in airports:
    print(k['name'], k['ident'])