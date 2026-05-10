import asyncio
import time


async def feladat(x):
    print(f"Start async: {x}")
    await asyncio.sleep(1)
    print(f"Kész async: {x}")
    return x * 2


async def async_main():
    start = time.time()

    feladatok = [feladat(i) for i in range(3)]
    eredmenyek = await asyncio.gather(*feladatok)

    end = time.time()
    print("Async eredmények:", eredmenyek)
    print(f"Async idő: {end - start:.2f} mp")


def sima_feladat(x):
    print(f"Start sima: {x}")
    time.sleep(1)
    print(f"Kész sima: {x}")
    return x * 2


def sima_main():
    start = time.time()

    eredmenyek = []
    for i in range(3):
        eredmenyek.append(sima_feladat(i))

    end = time.time()
    print("Sima eredmények:", eredmenyek)
    print(f"Sima idő: {end - start:.2f} mp")


# futtatás
sima_main()
input("Enter az async részhez...")
asyncio.run(async_main())