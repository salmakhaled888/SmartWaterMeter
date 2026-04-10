import serial
# from Adafruit_IO import Client, Feed, RequestError
# import requests

# #Adafruit
# ADAFRUIT_IO_KEY = 'aio_HGXO11mZvHqV5MtVDkTcVVLS4w0j' #define adafruint key of an account
# ADAFRUIT_IO_USERNAME = 'AndrewEffat' #username

# #connect with adafruit
# aio = Client(ADAFRUIT_IO_USERNAME, ADAFRUIT_IO_KEY)

# # Define feed key
# WATER_CAPACITY_FEED_KEY = 'water-capacity'

# try:
#   data = aio.receive(WATER_CAPACITY_FEED_KEY) # try to receive the feed data
# except RequestError:# create feed key in case the previous feed key was not found, and data was not received
#   feed = Feed(name=WATER_CAPACITY_FEED_KEY)
#   aio.create_feed(feed) #create feed
#   aio.send(WATER_CAPACITY_FEED_KEY, 0) #send initial value to feed


# # BLYNK_AUTH_TOKEN
# token = "_nCVchWmyVs9xjB5YEhfoG923aGsLW5O"

# #Call BLYNK API using get request and return response
# def readVirtualPin(token,pin):
#         api_url = "https://blynk.cloud/external/api/get?token="+token+"&"+pin #API link, token, button number
#         response = requests.get(api_url) #send request to BLYNK API, and wait for response
#         return response.content.decode() #Decode the response, since the data is sent encoded

# prev_data = 0

lora = serial.Serial(port='/dev/ttyS0', baudrate=9600, parity=serial.PARITY_NONE, stopbits=serial.STOPBITS_ONE, bytesize=serial.EIGHTBITS)

while True:
       
  lora.write_(b"1") #send