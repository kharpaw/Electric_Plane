```sql
/*
The flight_game database contains five tables.
The airport and country tables were taken from the previous database course.
*/
```


CREATE DATABASE IF NOT EXISTS flight_game;
USE flight_game;


-- Stores information about players' current games.
CREATE TABLE game (
    id int NOT NULL AUTO_INCREMENT,
    player_name varchar(40) NOT NULL,
    current_airport varchar(40) NOT NULL,
    battery int NOT NULL,
    score int NOT NULL,
    PRIMARY KEY (id)
);

-- Stores the goals that players can complete.
CREATE TABLE goal (
    id int NOT NULL AUTO_INCREMENT,
    name varchar(40) NOT NULL,
    description varchar(100),
    target int NOT NULL,
    PRIMARY KEY (id)
);


-- Stores the airports available in a specific game
-- and tracks whether each airport has been visited.
CREATE TABLE ports (
    id int NOT NULL AUTO_INCREMENT,
    game_id int NOT NULL,
    airport_ident varchar(40) NOT NULL,
    visited tinyint(1),
    PRIMARY KEY (id),
    KEY game_id (game_id),
    KEY airport_ident (airport_ident),
    CONSTRAINT ports_ibfk_1 FOREIGN KEY (game_id) REFERENCES game (id),
    CONSTRAINT ports_ibfk_2 FOREIGN KEY (airport_ident) REFERENCES airport (ident)
);


