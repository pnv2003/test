
import requests

def fetch():
    r = requests.get("https://httpbin.org/get")
    return r.json()

if __name__ == "__main__":
    print(fetch())
