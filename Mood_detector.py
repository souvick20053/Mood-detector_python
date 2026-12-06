#Mood Detector
while True:
    name=input("Enter the name:")
    mood=input("Enter the mood(Happy,Sad,Angry,Sad):").lower()
    match mood:
        case 'happy':
            print("Keep Smiling 😎")
        case 'sad':
            print("Don't worry 🫂")    
        case 'angry':
            print("Take a deep breath 😤")    
        case 'tired':
            print("Get some rest 😴")        
        case _:
            print("Invalid typing")    