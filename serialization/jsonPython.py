import json

def process_json(data: dict, filename: str) -> dict:
    with open(filename,'w') as file:
        json.dump(data,file)
    with open(filename, 'r') as file:
        deserialized_data = json.load(file)
    return deserialized_data


data = {'name':'Hamisi', 'age':21, 'city':'Nairobi'}

result = process_json(data, "data.json")

print(result)
