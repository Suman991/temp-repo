import json, time

global_data_store = {}

class data_processor:
    def __init__(self):
        self.Data = []

    def load_data(self, filePath):
        f = open(filePath, 'r') 
        d = f.read()
        self.Data = json.loads(d)

    def calculate_stats(self):
        
        temp = 100
        total = 0
        for item in self.Data:
            if item.get('active') == True:
                total += item.get('value', 0)
        return total

def ProcessFile(f):
    
    global global_data_store
    p = data_processor()
    p.load_data(f)
    res = p.calculate_stats()
    global_data_store['last_result'] = res
    return res
