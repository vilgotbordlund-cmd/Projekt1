'''
lagerhanterare_bil.py: En enkel lagerhanterare för bilar 
som lagrar produktinformation i en CSV-fil.

__author__  = "Vilgot Nordlund"
__version__ = "1.0.0"
__email__   = "vilgoterikedvin.nordlund@elev.ga.dbgy.se"
'''

import csv

cars = [
    {
        "id": 1,
        "make": "Volvo",
        "model": "XC60",
        "year": 2021,
        "engine": "I4",
        "condition": "Utmärkt",
        "desc": "En välvårdad SUV med god komfort och komplett servicehistorik.",
        "price": 329000.00,
        "quantity": 3
    },
    {
        "id": 2,
        "make": "Volkswagen",
        "model": "Golf",
        "year": 2018,
        "engine": "I4",
        "condition": "Gott skick",
        "desc": "Snål och pålitlig kombi som passar perfekt för vardagskörning.",
        "price": 145000.00,
        "quantity": 5
    },
    {
        "id": 3,
        "make": "BMW",
        "model": "320i",
        "year": 2020,
        "engine": "I4",
        "condition": "Nyskick",
        "desc": "Sportig sedan med M-sportpaket och lågt miltal.",
        "price": 289000.00,
        "quantity": 2
    },
    {
        "id": 4,
        "make": "Tesla",
        "model": "Model 3",
        "year": 2022,
        "engine": "Elmotor",
        "condition": "Nyskick",
        "desc": "Helt elektrisk sedan med lång räckvidd och autopilotsupport.",
        "price": 385000.00,
        "quantity": 4
    },
    {
        "id": 5,
        "make": "Toyota",
        "model": "Yaris Hybrid",
        "year": 2019,
        "engine": "I4",
        "condition": "Gott skick",
        "desc": "Bränslesnål hybrid med smidig storlek för stadstrafik.",
        "price": 125000.00,
        "quantity": 6
    },
    {
        "id": 6,
        "make": "Audi",
        "model": "A4 Avant",
        "year": 2017,
        "engine": "I4",
        "condition": "Okej skick",
        "desc": "Rymlig familjebil med Quattro fyrhjulsdrift och bra utrustning.",
        "price": 169000.00,
        "quantity": 3
    },
    {
        "id": 7,
        "make": "Ford",
        "model": "Mustang GT",
        "year": 2016,
        "engine": "V8",
        "condition": "Utmärkt",
        "desc": "Kraftfull V8-motor med fantastiskt ljud och manuell växellåda.",
        "price": 310000.00,
        "quantity": 1
    },
    {
        "id": 8,
        "make": "Kia",
        "model": "Ceed SW",
        "year": 2021,
        "engine": "I4",
        "condition": "Utmärkt",
        "desc": "Praktisk kombi med nybilsgaranti kvar och modern teknik.",
        "price": 195000.00,
        "quantity": 4
    },
    {
        "id": 9,
        "make": "Mercedes-Benz",
        "model": "C 220d",
        "year": 2019,
        "engine": "I4",
        "condition": "Gott skick",
        "desc": "Komfortabel långmilare med automatlåda och premiumkänsla.",
        "price": 240000.00,
        "quantity": 2
    },
    {
        "id": 10,
        "make": "Porsche",
        "model": "911 Carrera",
        "year": 2015,
        "engine": "F6 (Boxer 6)",
        "condition": "Samlarexemplar",
        "desc": "Välskött sportbil i toppskick med komplett auktoriserad historik.",
        "price": 750000.00,
        "quantity": 1
    },
    {
        "id": 1000,
        "make": "Nissan",
        "model": "Leaf",
        "year": 2020,
        "engine": "Elmotor",
        "condition": "Gott skick",
        "desc": "Prisvärd elbil med god räckvidd och låga ägandekostnader.",
        "price": 165000.00,
        "quantity": 3
    }
]

# Define the CSV file path
csv_file_path = "db_cars.csv"

# Write the products data to a CSV file
with open(csv_file_path, mode='w', newline='') as file:
    writer = csv.DictWriter(file, fieldnames=["id", "make", "model", "year", "engine", "condition", "desc", "price", "quantity"])    
    writer.writeheader()  # Write the header row
    writer.writerows(cars)  # Write the car data

print(f"Data successfully saved to {csv_file_path}")
