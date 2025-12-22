import requests

response = requests.post('http://localhost:5000/webhook', json={'mensaje': 'test','telegram_contacts':['7378381146','7378381146']})



