import RPi.GPIO as GPIO
import time

GPIO.setwarnings(False) # Ignore warning for now
GPIO.setmode(GPIO.BOARD) # Use physical pin numbering


LED_PIN = 10 
GPIO.setup(LED_PIN, GPIO.OUT, initial=GPIO.LOW)

while True:
    GPIO.OUT(LED_PIN,GPIO.HIGH)
    time.sleep(1)
    GPIO.OUT(LED_PIN,GPIO.LOW)
    time.sleep(1)