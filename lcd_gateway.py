from RPLCD.i2c import CharLCD
import time


LCD_ADDRESS = 0X27 # LCD Address
I2C_EXPANDER = 'PCF8574' # I2C Expander of Raspberry Pi
LCD_COLUMNS = 20 # Number of Columns
LCD_ROWS = 4 # Number of Rows

LCD_init = CharLCD(I2C_EXPANDER, LCD_ADDRESS, cols = LCD_COLUMNS, rows = LCD_ROWS) # Initialize LCD

while True:
    LCD_init.write_string('Hello GateWay')
    time.sleep(1)
    LCD_init.clear()
    
