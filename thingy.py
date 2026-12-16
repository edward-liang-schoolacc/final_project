import requests as r

get_url = "https://cs-api.pltw.org/"
user = "nethacknoob"

alerts = ["Cooking Fire", "Intruder Drill"]
severity_options = ["Information", "Warning", "Emergency"]
building = ["F", "G"]
digit_1 = ["1", "2", "3"]
digit_2 = ["0", "1", "2", "3", "4"]
digit_3 = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

def choose_location():
  print("Building letter: F, G")
  building_choice = input("Enter the letter of your choice: ").strip().upper()
  if building_choice not in building:
    raise ValueError("Choose F or G.")

  print("Building number first digit: 1, 2, 3")
  digit_1_choice = input("Enter the number of your choice: ").strip()
  if digit_1_choice not in digit_1:
    raise ValueError("Choose 1, 2, or 3 for the first digit.")

  print("Building number second digit: 0, 1, 2, 3, 4")
  digit_2_choice = input("Enter the number of your choice: ").strip()
  if digit_2_choice not in digit_2:
    raise ValueError("Choose a digit from 0 to 4 for the second digit.")

  print("Building number third digit: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9")
  digit_3_choice = input("Enter the number of your choice: ").strip()
  if digit_3_choice not in digit_3:
    raise ValueError("Choose a digit from 0 to 9 for the third digit.")

  location = building_choice + digit_1_choice + digit_2_choice + digit_3_choice
  print(location)
  return location

def choose_event():
  print("Event: Cooking Fire, Intruder Drill")
  event_choice = input("Enter the event of your choice: ").strip().casefold()
  event_options = {event.casefold(): event for event in alerts}
  if event_choice not in event_options:
    raise ValueError("Choose Cooking Fire or Intruder Drill.")
  event = event_options[event_choice]

  print("Severity: Information, Warning, Emergency")
  severity_choice = input("Enter the severity of your choice: ").strip().casefold()
  severity_options_by_name = {
    severity.casefold(): severity for severity in severity_options
  }
  if severity_choice not in severity_options_by_name:
    raise ValueError("Choose Information, Warning, or Emergency.")
  severity = severity_options_by_name[severity_choice]
  print(event + ", " + severity)
  return event, severity

def send_alert(event, severity, location):
  try:
    response = r.post(
      get_url + user,
      params={"text": event + ", " + severity + ", " + location},
      timeout=10,
    )
    response.raise_for_status()
    print("Alert sent successfully")
  except r.RequestException as e:
    print("Error: " + str(e))

def get_alerts():
  try:
    response = r.get(get_url + user, timeout=10)
    response.raise_for_status()
    data = response.json()
  except ValueError as e:
    print("Error reading the API's information:", e)
    return
  except r.RequestException as e:
    print("Error retrieving alerts:", e)
    return

  messages = data.get("strings") if isinstance(data, dict) else None
  if not isinstance(messages, list):
    print("Error: The server response did not contain a list of strings.")
    return

  if not messages:
    print("Nothing's on fire currently, don't worry")
  else:
    for message in messages:
      print("\n" + str(message))

def choose_action():
  print("Choose what you want to do:")
  print("1. Make an alert")
  print("2. Get alerts")
  action = input("Enter 1 or 2: ")
  return action

def run_program():
  action = choose_action()
  if action == "1":
    location = choose_location()
    event, severity = choose_event()
    send_alert(event, severity, location)
  else:
    get_alerts()

run_program()
