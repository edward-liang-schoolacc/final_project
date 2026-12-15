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

def choose_location():
  print("Building letter: F, G")
  building_choice = input("Enter the letter of your choice: ")
  if building_choice == "F":
    building_choice = 0
  if building_choice == "G":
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

choose_location()
