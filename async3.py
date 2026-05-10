import asyncio
import time

def blokkolo(x):
    time.sleep(1)
    return x * 2

async def main():
    loop = asyncio.get_running_loop()

    feladatok = [
        loop.run_in_executor(None, blokkolo, i)
        for i in range(3)
    ]

    eredmenyek = await asyncio.gather(*feladatok)
    print(eredmenyek)

asyncio.run(main())
