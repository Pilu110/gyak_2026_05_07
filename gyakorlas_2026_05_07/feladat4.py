import logging

logging.basicConfig(level=logging.DEBUG)

for i in range(1, 6):
    logging.debug("Kovetkezo elem:" + str(i))

    if i % 2 == 0:
        logging.info("Páros szám:" + str(i))