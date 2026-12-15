import requests as r

get_url = "https://cs-api.pltw.org/"
user = ""
#make the user later idk
post_url_append = "?text="
new_user = "newuser/"

alerts = ["Cooking Fire", "Intruder Drill"]
severity_options = ["Information", "Warning", "Emergency"]
building = ["F", "G"]
digit_1 = ["1", "2", "3"]
digit_2 = ["0", "1", "2", "3", "4"]
digit_3 = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

def get_alerts():
  try:
    response = r.get(get_url+user)
    alerts = response.json()
    if len(alerts)==0:
      print("Nothing's on fire currently, don't worry")
    else:
      for alert in alerts:
        print("\nTitle: "+alert["title"])
        print("\nLocation: "+alert[building]+alert[digit_1]+alert[digit_2]+alert[digit_3])
        print("\nMessage: "+alert["message"])
        if alert["severity_options"] == "Emergency":
          print("\nEmergency")
        elif alert["severity_options"] == "Warning":
          print("\nWarning")
        elif alert["severity_options"] == "Information":
          print("\nInformation")
  except Exception as e:
    print("Error:", e)
