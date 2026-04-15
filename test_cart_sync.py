import requests

def test_api_cart_addition():
    # 1. THE BACK-END (API): Send the data behind the scenes
    url = "https://dummyjson.com/carts/add"
    payload = {
        "userId": 1,
        "products": [
            {"id": 12, "quantity": 1} # Pretend Product 12 is a Laptop
        ]
    }
    
    # Send the POST request to the server
    response = requests.post(url, json=payload)
    
    # 2. THE API ASSERTION: Check if the server says "Created" (201) or "OK" (200)
    assert response.status_code in [200, 201] 
    
    # Let's print the server's reply so you can see it with your own eyes!
    print(f"\nServer Reply: {response.json()}")

    # ---------------------------------------------------------
    # 3. THE FRONT-END (UI): How it connects (Conceptual for now)
    # If this was an enterprise app, the next 3 lines of code would be:
    #
    # page.goto("https://www.dummyjson.com/cart")
    # cart_item = page.locator(".item-title")
    # expect(cart_item).to_contain_text("Laptop")
    # ---------------------------------------------------------