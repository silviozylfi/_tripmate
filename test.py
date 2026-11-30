from tools.flight_tool import search_flights
from backend import run_travel_agent
import asyncio
from mcp_client import get_all_tools

#res = tavily_search("Best hotels in India")
#print(res)

#res = search_flights("Plan a 7 days Japan trip from Bangladesh")
#print(res)

if __name__ == "__main__":
    asyncio.run(get_all_tools())
 