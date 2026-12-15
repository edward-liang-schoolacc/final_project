import requests as r

get_url = "https://cs-api.pltw.org/"
user = "nethacknoob"
#make the user later idk
post_url_append = "?text="
new_user = "newuser/"

alerts = ["Cooking Fire", "Intruder Drill"]
severity_options = ["Information", "Warning", "Emergency"]
building = ["F", "G"]
digit_1 = ["1", "2", "3"]
digit_2 = ["0", "1", "2", "3", "4"]
digit_3 = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

#define local variables here first

building_choice = 0
digit_1_choice = 0
digit_2_choice = 0
digit_3_choice = 0
event_choice = 0
severity_choice = 0

def choose_location():
  print("Building letter: F, G")
  building_choice = input("Enter the letter of your choice: ")
  if building_choice.lower() == "f":
    building_choice = 0
  if building_choice.lower() == "g":
    building_choice = 1

  print("Building number first digit: 1, 2, 3")
  digit_1_choice = int(input("Enter the number of your choice: "))

  print("Building number second digit: 0, 1, 2, 3, 4")
  digit_2_choice = int(input("Enter the number of your choice: "))

  print("Building number third digit: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9")
  digit_3_choice = int(input("Enter the number of your choice: "))

#  return building[building_choice] + digit_1[digit_1_choice-1] + digit_2[digit_2_choice] + digit_3[digit_3_choice]
  print(building[building_choice] + digit_1[digit_1_choice-1] + digit_2[digit_2_choice] + digit_3[digit_3_choice])

def choose_event():
  print("Event: Cooking Fire, Intruder Drill")
  event_choice = input("Enter the event of your choice: ")
  if str(event_choice).lower() == "cooking fire":
    event_choice = 0
  if str(event_choice).lower() == "intruder drill":
    event_choice = 1

  print("Severity: Information, Warning, Emergency")
  severity_choice = input("Enter the severity of your choice: ")
  if str(severity_choice).lower() == "information":
    severity_choice = 0
  if str(severity_choice).lower() == "warning":
    severity_choice = 1
  if str(severity_choice).lower() == "emergency":
    severity_choice = 2
  print(alerts[event_choice] + ", " + severity_options[severity_choice])

def send_alert():
  try:
    response = r.post(get_url+new_user+user+post_url_append+alerts[event_choice]+", "+severity_options[severity_choice]+", "+building[building_choice]+digit_1[digit_1_choice-1]+digit_2[digit_2_choice]+digit_3[digit_3_choice])
    print("Alert sent successfully")
  except Exception as e:
    print("Error: " + str(e))

def get_alerts():
  try:
    response = r.get(get_url+user)
    response.raise_for_status()
    alerts = response.json()
    if len(alerts)==0:
      print("Nothing's on fire currently, don't worry")
    else:
      for alert in alerts:
        print("\nTitle: " + alert["title"])
        print("\nLocation: " + alert["location"])
        print("\nMessage: " + alert["message"])
        severity = alert["severity"].lower()
        if severity == "emergency":
          print("\nEmergency")
        elif severity == "warning":
          print("\nWarning")
        elif severity == "information":
          print("\nInformation")
  except Exception as e:
    print("Error:", e)

choose_location()
choose_event()
send_alert()
