import pymongo
from pymongo import MongoClient
from enemy_soliders import Solider

class CRUD:
    def __init__(self,connction_string,database,collection):
        self.client = MongoClient(connction_string)
        self.database = database
        self.collection = collection


    def insert(self,solider):
        try:
            self.collection.insert_one(
                {"id":solider.id,
                 'first_name':solider.first_name,
                 'last_name':solider.last_name,
                 'phone_number':solider.phone_number,
                 'rank':solider.rank
                 },)
            return 'Document was successfully inserted'
        except:
            'An error occurred during insertion.'

    def read(self):
        result = self.collection.find({})
        return result


    def update(self,id_to_update,field):
        try:
            self.collection.update_one({'id':id_to_update},{'$set':field})
            return "Document was successfully updated"
        except:
            'An error occurred during update'


    def delete(self,id_to_drop):
        try:
            self.collection.delete_one({'id':id_to_drop})
            return 'Document was successfully deleted'
        except:
            'An error occurred during deletion'

    def close(self):
        self.client.close()





