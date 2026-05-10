import sys

print("Bemeneti parameterek:", sys.argv)
print("Bemeneti parameterek szama:", len(sys.argv))

import sys

print("A script neve:", sys.argv[0])

if len(sys.argv) > 1:
    print("Paraméterek:")

    for arg in sys.argv[1:]:
        print(arg)
else:
    print("Nincs paraméter megadva")