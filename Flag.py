import random 
import time
levels = {
  "easy": {
      "United States": "🇺🇸",
      "Canada": "🇨🇦", 
      "France": "🇫🇷",
      "Japan": "🇯🇵",
      "Brazil": "🇧🇷",
  },
  "medium": {
      "South Korea": "🇰🇷",
      "Sweden": "🇸🇪",
      "Argentina": "🇦🇷",
      "Nigera": "🇳🇬",
      "Thailand": "🇹🇭",
  },
    "hard": {
        "Bhutan": "🇧🇹",
        "Estonia": "🇪🇪",
        "Kyrgyzstan": "🇰🇬",
        "Seychelles": "🇸🇨",
        "Mozambique": "🇲🇿"
  },
}
  
def play_game():
choice = ""
while choice not in levels:
  choice = input("Please choose a level between (easy, medium, hard): ").strip().lower()

flag_list = list(levels[choice].items())
random.shuffle(flag_list)

score = 0 
time_limit = 10

print("Starting {choice} mode! you have {time_limit}s per flag. Good Luck!!!") 

for country in flag:
  print("flag: {flag}")
  start_time = time.time()
  guess = input("Which country is this flag?").strip().lower()
  time_taken = time.time() - start_time

  if time_taken > time_limit:
    print("Too slow! ({time_taken:.1}s) The answer was {country}")
  elif guess == country.lower():
    print("Correct! ({time_taken.1}s)")
  else:
    print("Not quite. The answer was {country}.")

print("Final Score: {score}/{len(flag_list)}")




