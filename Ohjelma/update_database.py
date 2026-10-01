from database import mysql_connection

connection = mysql_connection()

def update_player(kentta, player_name, akku):
    cursor = connection.cursor(dictionary=True)
    sql = f"UPDATE game SET current_airport = '{kentta['ident']}', battery = battery - {akku} WHERE player_name = '{player_name}'"
    cursor.execute(sql)
    connection.commit()
    cursor.close()