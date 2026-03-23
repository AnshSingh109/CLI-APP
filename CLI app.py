import requests

city = input("Enter a city: ")
url = f"https://wttr.in/{city}?format=j1"

try:
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        current = data["current_condition"][0]
        temp = current["temp_C"]
        desc = current["weatherDesc"][0]["value"]

        print("Temperature:", temp, "℃")
        print("Condition:", desc)

    else:
        print("Website is not able to fetch data")

except Exception as e:
    print("Failed:", e)


