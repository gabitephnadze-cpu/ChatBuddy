import requests
import yagmail
import dotenv
import os

dotenv.load_dotenv()
password = os.getenv('PASSWORD')
API_KEY = os.getenv('API_KEY')

lat = 41.6938
lon = 44.8015
url = f'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric'

response = requests.get(url)
temperature = response.json()['main']['temp']

sender_email = 'gabitephnadze@gmail.com'

yag = yagmail.SMTP(sender_email, password)

subject = 'Message'
body = f'Now, in Tbilisi the temperature is {temperature}, have a great day!'

yag.send(to='lelaberidze1981@gmail.com', subject=subject, contents=body)
