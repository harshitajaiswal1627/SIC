import json
data={'title':'The Old man and The Sea','ISBN':'12345','Author':'Ernest Hemingway'}
json_data=json.loads(json.dumps(data))
print(type(json_data))
print(json_data['title'])
print(json_data['ISBN'])
print(json_data['Author'])