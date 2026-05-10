import logging
import sys

logging.basicConfig(level=logging.DEBUG)

if len(sys.argv) == 1:
    logging.error("Nincs paraméter megadva!!")
    print("ERROR:" + str(logging.ERROR))
    sys.exit()

osszeg = 0
for i in sys.argv[1:]:
    try:
        logging.debug("Kovetkezo elem:" + i)
        osszeg += int(i)
    except ValueError:
        logging.error("Nem szam: " + i)

logging.info("Osszeg: " + str(osszeg))
