import RPi.GPIO as GPIO
import requests
import time
from ipcqueue import sysvmq
import queue as Queue

# BLYNK_AUTH_TOKEN
token = "_nCVchWmyVs9xjB5YEhfoG923aGsLW5O"

#Call BLYNK API using get request and return response
def readVirtualPin(token,pin):
        api_url = "https://blynk.cloud/external/api/get?token="+token+"&"+pin #API link, token, button number
        response = requests.get(api_url) #send request to BLYNK API, and wait for response
        return response.content.decode() #Decode the response, since the data is sent encoded

prev_data = 0

# Create a queue 
queue = sysvmq.Queue(5)

#configure the GPIO library to use it
GPIO.setwarnings(False) # Ignore warning for now
GPIO.setmode(GPIO.BOARD) # Use physical pin numbering


RELAYSIGNALPIN = 10 #GPIO pin  for relay.
GPIO.setup(RELAYSIGNALPIN, GPIO.OUT, initial=GPIO.LOW) #Set relay pin as output and initial status is low or 0, to keep the valve closed
while True:
    try:
        data = readVirtualPin(token,"v1") #Send request to BLYNK API using token and button number in BLYNK

        print("Data: ",data) # print the response of the get request

        if prev_data != data:
            #Check if button is on or the valid usage message is sent
            if  data == 1:
                print("PIN HIGH")
                GPIO.output(RELAYSIGNALPIN, GPIO.HIGH) #set relay pin to high
            #Check if button is off or the invalid usage message is sent
            elif data == 0:
                print("PIN LOW")
                GPIO.output(RELAYSIGNALPIN, GPIO.LOW) #set relay pin to low

            relay_pin_state = GPIO.input(RELAYSIGNALPIN)
            queue.put([relay_pin_state,0],msg_type = 0)
            
    except Queue.Empty:
        pass  # if queue is empty, do nothing
    
