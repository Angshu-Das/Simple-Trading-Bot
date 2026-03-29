from binance.client import Client
import os
from dotenv import load_dotenv

load_dotenv()

def get_client():
    client = Client(
        os.getenv("API_KEY"),
        os.getenv("API_SECRET")
    )

    # FORCE TESTNET FUTURES ENDPOINT
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    return client


if __name__ == "__main__":
    client = get_client()
    
    try:
        print("✅ Testing Futures Ping...")
        print(client.futures_ping())

        print("\n✅ Testing Exchange Info...")
        info = client.futures_exchange_info()
        print("Symbols Loaded:", len(info['symbols']))

    except Exception as e:
        print("❌ Error:", e)