# Greeting
print("🤖 Hello! I am SmartBot. What's your name?")
user_name = input()

# Welcome message
print(f"Nice to meet you, {user_name}! 😊")

# Ask age (NEW FEATURE)
print("How old are you?")
user_age = input()
print(f"Wow, {user_age} is a great age!")

# Ask mood
print("How are you feeling today? (good/bad/okay)")
user_mood = input().lower()

# Mood response
if user_mood == "good":
    print("That's awesome! Keep smiling 😄")
elif user_mood == "bad":
    print("Oh no! Hope your day gets better soon 💙")
elif user_mood == "okay":
    print("Got it! Hope something exciting happens today 🙂")
else:
    print("Hmm, emotions can be complicated 🤔")

# Ask hobby (NEW FEATURE)
print("What is your favorite hobby?")
user_hobby = input()
print(f"Nice! {user_hobby} sounds fun 🎯")

# Simple AI-like suggestion (NEW FEATURE)
if "game" in user_hobby.lower():
    print("Maybe try a new game today 🎮")
elif "read" in user_hobby.lower():
    print("Books are amazing! Keep reading 📚")
else:
    print("That’s a cool hobby! Keep enjoying it 👍")

# Ending conversation
print(f"\nIt was great chatting with you, {user_name}! 👋")
print("Goodbye! Have a great day 🚀")