# -*- coding: utf-8 -*-
"""
Created on Sun Dec 29 20:12:10 2024

@author: Avinash
"""

import sqlite3

# Create a database connection
conn = sqlite3.connect('user_data.db')
cursor = conn.cursor()

# Create a table for storing user credentials
cursor.execute('''CREATE TABLE IF NOT EXISTS users (
                    username TEXT UNIQUE NOT NULL, 
                    password TEXT NOT NULL)''')

conn.commit()
conn.close()

print("Database and table created successfully.")