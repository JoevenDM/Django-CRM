import mysql.connector

dataBase = mysql.connector.connect(
    host='localhost',
    user='root',
    password='updm1614'
)

# prepare a cursor
cursorObject = dataBase.cursor()

# create database
cursorObject.execute("CREATE DATABASE gamitdb")

print("All Done!")
