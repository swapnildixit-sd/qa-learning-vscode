import requests

def run():
    resp = requests.get("https://api.example.com/health")
    print("Status code:", resp.status_code)
    try:
        data = resp.json()
        print("Response JSON:", data)
        if resp.status_code == 200:
            print("API Health: PASS")
        else:
            print("API Health: FAIL")
    except Exception as e:
        print("API parse error", e)

if __name__ == "__main__":
    run()
