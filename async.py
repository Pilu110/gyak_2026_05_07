import asyncio

async def feladat(x):
    print(f"Start: {x}")
    await asyncio.sleep(1)  # nem blokkoló várakozás
    print(f"Kész: {x}")
    return x * 2

async def main():
    # "generátor jelleggel" hozzuk létre a feladatokat
    feladatok = [feladat(i) for i in range(3)]

    # egyszerre futtatjuk őket
    eredmenyek = await asyncio.gather(*feladatok)

    print("Eredmények:", eredmenyek)

asyncio.run(main())