# /// script
# dependencies = [
# "mysql-connector-python==9.3.0",
# ]
# ///

import mysql.connector
import sys
import os
import json


host = os.environ['host']
port = os.environ['port']
database = os.environ['database']
user = os.environ['user']
password = os.environ['password']


a = {'host': host, 'user': user, 'password': password, 'port': port, 'database': database}

connection = mysql.connector.connect(**a)
cursor = connection.cursor(dictionary=True)
cursor.execute(sys.argv[1])
while True:
    rows = cursor.fetchmany(100000)
    for row in rows:
        print(json.dumps(row, default=str))
    if not rows:
        break
cursor.close()
connection.close()
