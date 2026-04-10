from RPLCD.i2c import CharLCD
from ipcqueue import sysvmq
import time


LCD_ADDRESS = 0X27 # LCD Address
I2C_EXPANDER = 'PCF8574' # I2C Expander of Raspberry Pi
LCD_COLUMNS = 16 # Number of Columns
LCD_ROWS = 2 # Number of Rows

LCD_init = CharLCD(I2C_EXPANDER, LCD_ADDRESS, cols = LCD_COLUMNS, rows = LCD_ROWS) # Initialize LCD


while True:
    LCD_init.write_string('Hello')
    
    
