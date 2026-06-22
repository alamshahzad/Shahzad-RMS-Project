import json
import os

class FileManager:
    def read_data(self):
        with open("app/src/users.json",'r') as file:
            data = json.load(file)
            return data
        
    

    def save_data(self,data):
        with open("app/src/users.json",'w') as file:
            json.dump(data,file,indent=4)


    def read_orders(self):

        if not os.path.exists("app/src/orders.json"):
            return []

        with open("app/src/orders.json", "r") as file:
            try:
                return json.load(file)
            except:
                return []

    def save_orders(self, data):

        with open("app/src/orders.json", "w") as file:
            json.dump(data, file, indent=4)