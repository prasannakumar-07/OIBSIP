import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import webbrowser
import time
import requests
import smtplib




listener = sr.Recognizer()
listener.energy_threshold = 300
listener.dynamic_energy_threshold = True

engine = pyttsx3.init()
engine.setProperty('rate', 180)
voices = engine.getProperty('voices')
engine.setProperty('voices',voices[1].id)
def speak(text):
  engine.say(text)
  
  engine.runAndWait()
def take_command():
    command = ""
    try:
        with sr.Microphone() as source:
            print("listening.....")
            voice = listener.listen(source)
            command =  listener.recognize_google(voice)
            command = command.lower()
            if "alexa" in command:
              command = command.replace("alexa", "").strip()
            
              print(command)

    except:
        pass
    return command

def run_alexa():
   command = take_command()
   print(command)
   if 'play' in command:
        song = command.replace('play', '')
        
        speak('playing'+song)
        pywhatkit.playonyt(song)
        
   elif 'time' in command:
       current_time = datetime.datetime.now().strftime('%I:%M %p')
       print(current_time)
       speak("current time is "+current_time)
   elif 'date' in command:
    
    date = datetime.datetime.now().strftime('%d %B %Y')

    print(date)
    speak("Today's date is " + date)
   elif 'who is' in command:
        person = command.replace('who is', '').strip()

        try:
            info = wikipedia.summary(person, sentences=2)
            print(info)
            speak(info)

        except wikipedia.exceptions.PageError:
            speak("Sorry, I could not find that person on Wikipedia.")

        except wikipedia.exceptions.DisambiguationError as e:
            speak("There are multiple results. Please be more specific.")

        except Exception as e:
            print(e)
            speak("Something went wrong.")
   elif 'youtube' in command:
       speak("opening youtube")
       webbrowser.open('https://www.youtube.com')
   elif 'google' in command:
           speak("opening google")
           webbrowser.open('https://www.google.com')
   elif 'chat' in command:
           speak("opening chatgpt")
           webbrowser.open('https://chatgpt.com')
   elif 'reminder' in command:
           speak("what is the reminder time")
           seconds = take_command()
           speak("what the reminder")
           reminder = take_command()
           speak("Reminder set")
           seconds = ''.join(filter(str.isdigit, seconds))
           if seconds:
              time.sleep(int(seconds))
              speak(reminder)
           else:
                speak("I didn't understand the time")
   elif 'weather' in command:
    
            api_key = "your_API_key"

            # Get current location automatically
            location_data = requests.get("https://ipinfo.io").json()

            city = location_data.get('city')

            if city is None:
                speak("Sorry, I cannot detect your location")
            else:
                url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

                data = requests.get(url).json()

                if 'main' in data:

                    temperature = data['main']['temp']
                    description = data['weather'][0]['description']

                    report = f"The weather in your location {city} is {temperature} degree Celsius with {description}"

                    print(report)
                    speak(report)

                else:
                    speak("Weather data not available")
   elif 'email' in command:
    
            server = smtplib.SMTP("smtp.gmail.com", 587)

            server.starttls()

            server.login("yourgmail@gmail.com", "your_app_password")

            server.sendmail(
                "yourgmail@gmail.com",
                "friend@gmail.com",
                "Hello from Alexa"
            )

            server.quit()

            speak("Email sent")
        
       
       
while True:
    run_alexa() 
    