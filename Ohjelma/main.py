from database import mysql_connection
from calculation import distance_between_airpots, calculate_battery_usage
from current_airport import current_airport
from update_database import update_player

connection = mysql_connection()


def random_airport(limit=1):
    cursor = connection.cursor(dictionary=True)
    sql = """SELECT airport.ident, airport.name AS airport_name,
    airport.iso_country, country.name AS country_name,
    latitude_deg, longitude_deg
    FROM airport JOIN country ON airport.iso_country = country.iso_country
    WHERE airport.type IN ('large_airport', 'medium_airport', 'small_airport')
    ORDER BY RAND() LIMIT %s;"""
    cursor.execute(sql, (limit,))
    tulos = cursor.fetchall()
    cursor.close()
    return tulos


def player(name, start, battery, score):
    cursor = connection.cursor(dictionary=True) # tällä pystyy luoda pelaajan ja muuttaa sen aloitus arvoja
    sql1 = f"select * from game where player_name = '{name}';"
    cursor.execute(sql1)
    tulos = cursor.fetchall()
    if cursor.rowcount <= 0: # kattoo rivit
        sql = "INSERT INTO game (player_name, current_airport, battery, score) VALUES (%s, %s, %s, %s);"
        cursor.execute(sql, (name, start, battery, score))
        # Save starting airports to ports
        game_id = cursor.lastrowid
        sql_port = """
            INSERT INTO ports (game_id, airport_ident, visited)
            VALUES (%s, %s, %s)
            """
        cursor.execute(sql_port,(game_id, start, 1))
        connection.commit()
        cursor.close()
        return True
    else:
        cursor.close()
        return False


def stats(player_name=None): #tällä voi hakea eri stats
    cursor = connection.cursor(dictionary=True)
    if player_name:
        sql = "SELECT game.player_name, game.current_airport, country.name AS country_name, game.battery, game.score FROM game JOIN airport ON game.current_airport = airport.ident JOIN country ON airport.iso_country = country.iso_country WHERE game.player_name = %s ORDER BY game.id DESC LIMIT 1;"
        cursor.execute(sql, (player_name,))
    else:
        sql = "SELECT game.player_name, game.current_airport, country.name AS country_name, game.battery, game.score FROM game JOIN airport ON game.current_airport = airport.ident JOIN country ON airport.iso_country = country.iso_country;"
        cursor.execute(sql)
        tulos = cursor.fetchall()
        cursor.close()

    print("\n--- PELAAJAN STATS ---")
    if tulos:
        for p in tulos:
            print(f"Pelaaja: {p['player_name']} | Lentokenttä: {p['current_airport']} | Maa: {p['country_name']} | Akku: {p['battery']}% | Pisteet: {p['score']}")
    else:
        print("Tietoja ei löytynyt.")
        print("----------------------\n")
        return tulos



def game_loop():
    print("----------------")
    print("Tervetuloa Pelaamaan")
    print("Electric Airplane")
    print("----------------\n              ")

    Player_name = input("Syötä nimesi: ")
    start = random_airport(1)

    if start:
        kentta = start[0]
        if player(Player_name, kentta['ident'], 100, 0):
            print("\n==============================")
            print("         PELI ALKAA!")
            print("==============================")
            print(f"Pelaaja: {Player_name}")
            print()
            print(f"Aloituslentokenttä: {kentta['airport_name']}")
            print(f"Tunnus: {kentta['ident']}")
            print(f"Maa: {kentta['country_name']} ({kentta['iso_country']})")
            print()
            print("Akku: 100%")
            print("Pisteet: 0")
            print("==============================\n")
        else:
            while True:
                vaihto_ehdot = random_airport(10)
                num = 1
                print("\nValitse lentokenttä.\n")
                for i in vaihto_ehdot:
                    hhh = (i['latitude_deg'], i['longitude_deg'])
                    print(f"{num} Kenttä {i['airport_name']} ({i['ident']}), Maa{i['country_name']}: etäisyys {round(distance_between_airpots(current_airport(Player_name), hhh), 2)} km.")
                    num += 1
                valinta = int(input("\nMinkä valitset: "))
                valittu_kentta = vaihto_ehdot[valinta - 1]
                valittu_kentta_cordinaatit = (valittu_kentta['latitude_deg'], valittu_kentta['longitude_deg'])
                akku = calculate_battery_usage(distance_between_airpots(current_airport(Player_name), valittu_kentta_cordinaatit))
                update_player(valittu_kentta, Player_name, akku)


    else:
        print("Alotuslentokenttä ei löytynyt.")

game_loop()
