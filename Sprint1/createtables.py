import creds
from sql import create_connection
from sql import execute_query

#creating connection to mysql database
myCreds = creds.Creds()
conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)

# customer table
create_customer_table = """
CREATE TABLE IF NOT EXISTS customer(
id INT AUTO_INCREMENT,
firstname VARCHAR(255) NOT NULL,
lastname VARCHAR(255) NOT NULL,
email VARCHAR(255) NOT NULL,
PRIMARY KEY (id)
)"""
execute_query(conn, create_customer_table)

# category table
create_category_table = """
CREATE TABLE IF NOT EXISTS category(
id INT AUTO_INCREMENT,
categoryname VARCHAR(255) NOT NULL,
description VARCHAR(255),
PRIMARY KEY (id)
)"""
execute_query(conn, create_category_table)

# equipment table
create_equipment_table = """
CREATE TABLE IF NOT EXISTS equipment(
id INT AUTO_INCREMENT,
equipmentname VARCHAR(255) NOT NULL,
categoryid INT NOT NULL,
dailyrate DECIMAL(10,2) NOT NULL,
quantityavailable INT NOT NULL,
FOREIGN KEY fk_categoryid(categoryid) REFERENCES category(id),
PRIMARY KEY (id)
)"""
execute_query(conn, create_equipment_table)

# rental transaction table
create_rental_table = """
CREATE TABLE IF NOT EXISTS rentaltransaction(
id INT AUTO_INCREMENT,
date DATE NOT NULL,
customerid INT NOT NULL,
equipmentid INT NOT NULL,
quantity INT NOT NULL,
FOREIGN KEY fk_rental_customerid(customerid) REFERENCES customer(id),
FOREIGN KEY fk_rental_equipmentid(equipmentid) REFERENCES equipment(id),
PRIMARY KEY (id)
)"""
execute_query(conn, create_rental_table)

# return transaction table
create_return_table = """
CREATE TABLE IF NOT EXISTS returntransaction(
id INT AUTO_INCREMENT,
date DATE NOT NULL,
customerid INT NOT NULL,
equipmentid INT NOT NULL,
quantity INT NOT NULL,
FOREIGN KEY fk_return_customerid(customerid) REFERENCES customer(id),
FOREIGN KEY fk_return_equipmentid(equipmentid) REFERENCES equipment(id),
PRIMARY KEY (id)
)"""
execute_query(conn, create_return_table)
