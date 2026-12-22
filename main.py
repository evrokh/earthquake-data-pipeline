from api import get_earthquakes
from database import (
    get_connection,
    create_table,
    insert_earthquakes
)

def main():
    print("Start")

    #Extract
    earthquakes = get_earthquakes()
    print(f"Received {len(earthquakes)} earthquakes")

    #Load
    with get_connection() as conn:
        with conn.cursor() as cursor:
            create_table(cursor)
            inserted = insert_earthquakes(cursor, earthquakes)

    print(f"Inserted {inserted} new records")
    print(f"Pipeline completed successfully")


if __name__ == "__main__":
    main()

