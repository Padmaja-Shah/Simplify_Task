import requests
import time
import sys

BASE_URL = "http://127.0.0.1:8000"
USER_ID = "test_user_123"

def run_tests():
    print("--- Testing /ask Endpoint ---")
    
    # Send a query asking about gold
    payload_ask = {
        "user_id": USER_ID,
        "query": "Is it a good time to buy gold right now?"
    }
    
    resp = requests.post(f"{BASE_URL}/ask", json=payload_ask)
    if resp.status_code != 200:
        print(f"Error calling /ask: {resp.text}")
        sys.exit(1)
        
    data = resp.json()
    print(f"Query: {payload_ask['query']}")
    print(f"Response: {data['response']}")
    print(f"Gold Intent detected: {data['is_gold_intent']}")
    print()

    if data.get("is_gold_intent"):
        print("--- Testing /buy-gold Endpoint ---")
        
        # User agrees and makes a 10 rupee purchase
        payload_buy = {
            "user_id": USER_ID,
            "amount_inr": 10.0
        }
        
        resp_buy = requests.post(f"{BASE_URL}/buy-gold", json=payload_buy)
        if resp_buy.status_code != 200:
            print(f"Error calling /buy-gold: {resp_buy.text}")
            sys.exit(1)
            
        buy_data = resp_buy.json()
        print(f"Status: {buy_data['status']}")
        print(f"Message: {buy_data['message']}")
        print(f"Amount Invested (INR): {buy_data['invested_inr']}")
        print(f"Gold Credited (grams): {buy_data['gold_credited_grams']}")
        print(f"Transaction ID: {buy_data['transaction_id']}")
        
        print("\nAll tests passed successfully!")
    else:
        print("Test Failed: AI did not detect gold intent or we didn't mock properly.")

if __name__ == "__main__":
    # Wait for server to start
    time.sleep(2)
    run_tests()
