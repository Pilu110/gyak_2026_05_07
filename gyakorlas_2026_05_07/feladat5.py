import asyncio

async def valami_ketszerese(x):
    await asyncio.sleep(1)
    return 2 * x

async def kiirja_ezt(x):
    await asyncio.sleep(1)
    print("Ez kiirva:" + x)


async def hibat_dob():
    await asyncio.sleep(1)
    try:
        raise Exception("Hibat dobtam!")
    except Exception as ex:
        print("Hibat dobott:" + str(ex))

async def main():
    harom_feladat = [valami_ketszerese(2), kiirja_ezt("Hello"), hibat_dob()]
    eredmenyek = await asyncio.gather(*harom_feladat)

    print(eredmenyek)


asyncio.run(main())