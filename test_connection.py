import asyncio
from src.monitor import check_all

async def main():

    """Call check_all()"""
    results = await check_all()
    for result in results:
        print(result)
    
asyncio.run(main())
