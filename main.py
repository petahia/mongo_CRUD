from pymongo import MongoClient
from enemy_soliders import Solider
from crud_to_mongo import CRUD

solider1 = Solider(8304053,'petahia','menahem','0544274000',3)
solider2 = Solider(8343773,'shuki','heftler','053667221',2)
solider3 = Solider(8233571,'shahar','cohen','052763344',2)

connction_string = "mongodb://localhost:27017/"
client = MongoClient(connction_string)
database = client['enemy_soldiers']
collection = database['soldier_details']

crud = CRUD(connction_string,database,collection)


# print(crud.insert(solider1))
# print(crud.delete(8304053))
# print((crud.update(8304053,{'phone_number':'0536400066'})))
# print(list(crud.read()))



