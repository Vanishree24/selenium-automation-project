import requests

def test_get_user_api():
    # 1. API URL (இது ஒரு Free Testing API)
    url = "https://jsonplaceholder.typicode.com/users/1"
    
    # 2. API-க்கு ஒரு GET Request அனுப்புறோம்
    response = requests.get(url)
    
    # 3. Status Code செக் பண்றோம் (200 வந்தா Success)
    print("\nStatus Code:", response.status_code)
    assert response.status_code == 200
    
    # 4. வர்ற டேட்டா-வை (JSON) பிரிச்சு பார்க்கிறோம்
    data = response.json()
    print("User Name:", data['name'])
    
    # 5. டேட்டா கரெக்டானு செக் பண்றோம்
    assert data['name'] == "Leanne Graham"
    print("API Test Passed!")