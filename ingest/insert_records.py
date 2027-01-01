import psycopg
import os
from weatherstack_apiRequest import mock_fetch_data


def connect_to_db():
    print("1__Connecting to the PG db...")
    try:
        conn = psycopg.connect(
            host= "localhost",
            port= os.getenv("pg_port"),
            dbname= os.getenv("pg_db"),
            user= os.getenv("pg_user"),
            password= os.getenv("pg_password"),
        )
        return conn
    except psycopg.Error as e:
        print(f"!!! DB connnection FAILED:: {e}")
        raise

def create_table(conn):
    print("Creating table if not exists...")
    try:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE SCHEMA IF NOT EXISTS ws;
            CREATE TABLE IF NOT EXISTS ws.raw_weather (
                id SERIAL PRIMARY KEY,
                city TEXT,
                temperature FLOAT,
                weather_descriptions TEXT,
                wind_speed FLOAT,
                time TIMESTAMP,
                inserted_at TIMESTAMP DEFAULT NOW(),
                utc_offset TEXT
            );
        """)
        conn.commit()
        print("Table was created.")
    except psycopg.Error as e:
        print(f"Failed to create table: {e}")
        raise


def insert_records(conn, data):
    print("Inserting weather data into db...")
    try:
        weather = data['current']
        location = data['location']
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO ws.raw_weather (
                city,
                temperature,
                weather_descriptions,
                wind_speed,
                time,
                inserted_at,
                utc_offset
            ) VALUES (%s, %s, %s, %s, %s, NOW(), %s)
        
        """,(
            location['name'],
            weather['temperature'],
            weather['weather_descriptions'][0],
            weather['wind_speed'],
            location['localtime'],
            location['utc_offset']
        ))
        conn.commit()
        print("Data successfully inserted.")
    except psycopg.Error as e:
        print(f"!!! Error: {e}")
        raise

data = mock_fetch_data()
conn = connect_to_db()
create_table(conn)
insert_records(conn, data)