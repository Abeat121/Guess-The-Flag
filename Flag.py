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
      "Nigeria": "🇳🇬",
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

aliases = {
  "United States": {"united states", "usa", "u.s.", "u.s.a", "america"},
}

def is_correct_guess(guess, country):
  valid_answers = aliases.get(country, {country.lower()})
  return guess.strip().lower() in valid_answers
def play_game():
  choice = ""
  while choice not in levels:
    choice = input("Please choose a level between (easy, medium, hard): ").strip().lower()

  flag_list = list(levels[choice].items())
  random.shuffle(flag_list)

  score = 0 
  time_limit = 10

  print(f"Starting {choice} mode! you have {time_limit}s per flag. Good Luck!!!") 

  for country, flag in flag_list:
    print(f"flag: {flag}")
    start_time = time.time()
    guess = input("Which country is this flag? ").strip().lower()
    time_taken = time.time() - start_time

    if time_taken > time_limit:
      print(f"Too slow! ({time_taken:.1f}s) The answer was {country}")
    elif is_correct_guess(guess, country):
      score += 1
      print(f"Correct! ({time_taken:.1f}s)")
    else:
      print(f"Not quite. The answer was {country}.")

  print(f"Final Score: {score}/{len(flag_list)}")

play_game()
