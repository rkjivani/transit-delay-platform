import os

import psycopg2

from dotenv import load_dotenv

load_dotenv()


DB_CONFIG = {

    "host": os.getenv(
        "POSTGRES_HOST",
        "localhost"
    ),

    "port": int(
        os.getenv("POSTGRES_PORT", "5432")
    ),

    "dbname": os.getenv(
        "POSTGRES_DB",
        "transit_db"
    ),

    "user": os.getenv(
        "POSTGRES_USER",
        "transit_user"
    ),

    "password": os.getenv(
        "POSTGRES_PASSWORD",
        "change_this_password"
    )
}


def get_connection():

    return psycopg2.connect(**DB_CONFIG)


def test_connection():

    connection = get_connection()

    try:

        with connection.cursor() as cursor:

            cursor.execute("SELECT version();")

            result = cursor.fetchone()

            print("PostgreSQL connection successful.")
            print(result[0])

    finally:

        connection.close()


if __name__ == "__main__":

    test_connection()