from database import mysql_connection

connection = mysql_connection()
connection.autocommit = True 

def update_player(kentta, player_name, akku):
    cursor = connection.cursor(dictionary=True)
    sql = f"UPDATE game SET current_airport = '{kentta['ident']}', battery = battery - {akku}, score = score +1 WHERE player_name = '{player_name}'" # udatee pelaajan kentän, akun ja pisteet
    cursor.execute(sql)
    connection.commit()
    cursor.close()