'''
lagerhanterare_bil.py: En enkel lagerhanterare för bilar 
som lagrar produktinformation i en CSV-fil.

__author__  = "Vilgot Nordlund"
__version__ = "1.0.0"
__email__   = "vilgoterikedvin.nordlund@elev.ga.dbgy.se"
'''
import csv
import subprocess
import locale
import os
import time

CSV_FILE = 'db_cars.csv'


# Gör om priset till svensk valuta
def format_currency(value):
   return locale.currency(value,grouping=True)


# Visar alla bilar i listan
def list_cars(cars):
   # Visa alla kolumner som läses från CSV-filen.
   print("ID | Märke | Modell | År | Motor | Skick | Beskrivning | Pris | Antal")
   for car in cars:
      print(
         f"{car['id']} | {car['make']} | {car['model']} | "
         f"{car['year']} | {car['engine']} | {car['condition']} | "
         f"{car['desc']} | {format_currency(car['price'])} | "
         f"{car['quantity']}"
      )


# Visar all info om en bil
def view_car(idx, cars):
   subprocess.run('cls', shell=True) # rensar terminalen

   car = cars[idx]
   print(f"ID: {car['id']}")
   print(f"Märke: {car['make']}")
   print(f"Modell: {car['model']}")
   print(f"Årsmodell: {car['year']}")
   print(f"Motor: {car['engine']}")
   print(f"Skick: {car['condition']}")
   print(f"Beskrivning: {car['desc']}")
   print(f"Pris: {format_currency(car['price'])}")
   print(f"Antal: {car['quantity']}")


# Läser in alla bilar från csv filen
def load_data(filemake):
   cars = []           #lista

   with open(filemake, 'r', encoding='utf-8-sig', newline='') as file:
      reader = csv.DictReader(file) # läser raderna som dictionaries
      for row in reader:
         id = int(row['id'])
         make = row['make']
         model = row['model']
         year = int(row['year'])
         engine = row['engine']
         condition = row['condition']
         desc = row['desc']
         price = float(row['price'])
         quantity = int(row['quantity'])

         cars.append(
               {                   
                  "id": id,       
                  "make": make,
                  "model": model,
                  "year": year,
                  "engine": engine,
                  "condition": condition,
                  "desc": desc,
                  "price": price,
                  "quantity": quantity
               }
         )

   return cars


# Sparar bilarna i csv filen
def save_data(filename, cars):
   with open(filename, 'w', encoding='utf-8', newline='') as file:
      writer = csv.DictWriter(
         file,
         fieldnames=[
            'id', 'make', 'model', 'year', 'engine',
            'condition', 'desc', 'price', 'quantity'
         ]
      )
      writer.writeheader()
      writer.writerows(cars)


# Kollar så att användaren skriver in rätt typ av värde
# Trycker man enter behålls gamla värdet om det finns
def input_field(label, current=None, convert=str):
   while True:
      suffix = f" [{current}]" if current is not None else ""
      value = input(f"{label}{suffix}: ").strip()
      if not value and current is not None:
         return current
      try:
         if value:
            return convert(value)
      except ValueError:
         pass
      print("Ange ett giltigt värde.")
      time.sleep(1)



# Menyfunktioner för att hitta, lägga till, ta bort och ändra en bil.
# Hittar bilen med det id man skriver in
def get_car_by_id(cars):
   try:
      car_id = int(input("Ange bilens ID: ").strip())
   except ValueError:
      print("ID måste vara ett heltal.")
      time.sleep(1)
      return None

   car = next((item for item in cars if item['id'] == car_id), None)
   if car is None:
      print("Det finns ingen bil med det ID-numret.")
      time.sleep(1)
   return car


# Lägger till en ny bil och sparar den
def add_car(cars, filename):
   car = {
      'id': max((item['id'] for item in cars), default=0) + 1,
      'make': input_field("Märke"),
      'model': input_field("Modell"),
      'year': input_field("År", convert=int),
      'engine': input_field("Motor"),
      'condition': input_field("Skick"),
      'desc': input_field("Beskrivning"),
      'price': input_field("Pris", convert=float),
      'quantity': input_field("Antal", convert=int),
   }
   cars.append(car)
   save_data(filename, cars)
   print(f"Bilen lades till med ID {car['id']}.")


# Tar bort bilen man valt och sparar listan
def delete_car(cars, filename):
   car = get_car_by_id(cars)
   if car is not None:
      cars.remove(car)
      save_data(filename, cars)
      print("Bilen har tagits bort.")


# Ändrar infon på en bil
def edit_car(cars, filename):
   car = get_car_by_id(cars)
   if car is not None:
      fields = [
         ('make', "Märke", str),
         ('model', "Modell", str),
         ('year', "År", int),
         ('engine', "Motor", str),
         ('condition', "Skick", str),
         ('desc', "Beskrivning", str),
         ('price', "Pris", float),
         ('quantity', "Antal", int),
      ]
      for key, label, convert in fields:
         car[key] = input_field(label, car[key], convert)# ändrar värdet eller behåller det gamla
      save_data(filename, cars)# sparar ändringarna
      print("Bilen har uppdaterats.")

locale.setlocale(locale.LC_ALL, 'sv_SE.UTF-8')  

subprocess.run('cls',shell=True)

cars = load_data(CSV_FILE)

# Bygger upp tabellen med alla bilar
def view_inventory(cars):
    header = (
        f"{'#':<6} "
        f"{'NAMN':<26} "
        f"{'BESKRIVNING':<51} "
        f"{'PRIS':<15} "
        f"{'KVANTITET':<10}"
    )

    separator = "-" * 110
    rows = [] # tom lista för raderna

    for car in cars:
        car_id = car['id']
        name = f"{car['make']} {car['model']}"
        desc = car['desc']
        if len(desc) > 51:
         desc = desc[:48] + "..."
        price = format_currency(car['price'])
        quantity = car['quantity']

        row = (
            f"{car_id:<6} "
            f"{name:<26} "
            f"{desc:<51} "
            f"{price:<15} "
            f"{quantity:<10}"
        )

        rows.append(row) # lägger in raden i listan

    return "\n".join([header, separator] + rows)


while True:
    os.system("cls")

    # Visa inventory tabellen
    print(view_inventory(cars))

    print("-" * 110)

    option = input(
        "Vad vill du göra? "
        "[V = visa beskrivning | L = lägg till | T = ta bort | "
        "E = ändra | Q = avsluta] "
    ).strip() # tar bort extra mellanslag från input

    if option.upper() == 'Q':
        break

    elif option.upper() == 'L':
        add_car(cars, CSV_FILE)

    elif option.upper() == 'T':
        delete_car(cars, CSV_FILE)

    elif option.upper() == 'E':
        edit_car(cars, CSV_FILE)

    elif option.upper() == 'V' or option.isdigit():

        if option.upper() == 'V':
            car = get_car_by_id(cars)

        else:
            car = next(
                (
                    item
                    for item in cars
                    if item['id'] == int(option)
                ),
                None
            )

            if car is None:
                print("Det finns ingen bil med det ID-numret.")
                time.sleep(1)

        if car is not None:
            view_car(cars.index(car), cars) # hittar platsen i listan och visar bilen
            input("Tryck Enter för att fortsätta...")

    else:
        print("Ogiltigt val.")
        time.sleep(1)