import logging

logging.basicConfig(level=logging.DEBUG)

lista = [10, 5, 0, "a", 2]

for i in lista:
    try :
        eredmeny = 100 / i
        logging.info("Eredmeny: " + str(eredmeny))
    except TypeError:
        logging.error("Nem szam: " + i)
    except ZeroDivisionError:
        logging.error("Nullaval osztottunk!")