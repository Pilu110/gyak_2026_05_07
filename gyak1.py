import logging
from ftplib import error_reply

logging.basicConfig(filename="logs.txt", level=logging.DEBUG)

x = 5
y = 0


logging.info("Hello World")

if y == 0:
    logging.warning("Vigyázat! 0 az y")

eredmeny = None
try :
    eredmeny = x / y
except ZeroDivisionError as e:
    logging.error("Nullával osztottunk!")

if eredmeny:
    logging.debug("eredmeny :" + str(eredmeny))

logging.info("Hello World")
logging.info("Hello World")
logging.debug("Hello World")
logging.info("Hello World")
print(eredmeny)