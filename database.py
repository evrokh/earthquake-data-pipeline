import psycopg2
from config import DB_CONFIG

def get_connection():
    return psycopg2.connect(**DB_CONFIG)

def create_table(cursor):
    cursor.execute("""
                    CREATE TABLE IF NOT EXISTS earthquake_events (
                        event_id VARCHAR(100) PRIMARY KEY,
                        magnitude NUMERIC(4, 2),
                        place TEXT,
                        event_time TIMESTAMPTZ,
                        longitude DOUBLE PRECISION,
                        latitude DOUBLE PRECISION,
                        depth_km DOUBLE PRECISION
                    );
                    """)

def insert_earthquakes(cursor, earthquakes):
    query = """
            INSERT INTO earthquake_events (
                event_id,
                magnitude,
                place,
                event_time,
                longitude,
                latitude,
                depth_km
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (event_id) DO NOTHING;
            """

    values = [
             (
              item["event_id"],
              item["magnitude"],    
              item["place"],    
              item["event_time"],    
              item["longitude"],    
              item["latitude"], 
              item["depth_km"]         
             ) for item in earthquakes
             ]

    cursor.executemany(query, values)

    return cursor.rowcount
    