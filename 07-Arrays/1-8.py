computer_games = [
   "Minecraft", "Fortnite", "Cyberpunk 2077", "The Witcher 3",
   "League of Legends", "Valorant", "Grand Theft Auto V", 
   "Elden Ring", "Apex Legends", "Call of Duty: Warzone"
]

sorted_games = sorted(computer_games)

game = 0
while game < len(computer_games):
    print(f'{game + 1}. {sorted_games[game]}')
    game += 1
