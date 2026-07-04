import aiohttp

SERVICES = {
    "psn": "https://status.playstation.com/data/statuses/region/SCEA.json",
    "ubisoft": "https://www.ubisoft.com",
    "poe2": "https://www.pathofexile.com/api/leagues"
}

async def check_psn():
    """Check PlayStation Network status."""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(SERVICES["psn"]) as response:
                data = await response.json() 
                is_online = not data["status"]  # True if empty, False if has issues
                status = f"{len(data['status'])} active incident(s)"  if data["status"]  else "All services operational!"  
                return {
                    "name": "PlayStation Network",
                    "is_online": is_online,
                    "status": status,
                    "url": SERVICES["psn"]
                }
    except Exception as e:
        return {
            "name": "PlayStation Network",
            "is_online": False,
            "status": f"Error: {str(e)}",
            "url": SERVICES["psn"]
        }
        
async def check_http_service(name, key):
    """Check http service using name and key paramenters."""
    try:
        async with aiohttp.ClientSession() as session:
            headers = {"User-Agent": "PSNMonitorBot/1.0"}
            async with session.get(SERVICES[key], headers=headers) as response:
                is_online = response.status == 200
                status = "Responding normally" if is_online else f"HTTP {response.status}"
                return {
                    "name": name,
                    "is_online": is_online,
                    "status": status,
                    "url": SERVICES[key]
                }
    except Exception as e:
        return {
            "name": name,
            "is_online": False,
            "status": f"Error: {str(e)}",
            "url": SERVICES[key]
        }
        
async def check_ubisoft():
    """Check Division 2 status"""
    return await check_http_service("Ubisoft", "ubisoft")
    
async def check_poe2():
    return await check_http_service("Path of Exile 2", "poe2")
    
async def check_all():
    return [
        await check_psn(),
        await check_ubisoft(),
        await check_poe2()
    ]
    
    

                
                
    
