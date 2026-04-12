import random

def play_game():
    ballpit = ["svart", "svart", "svart", "vit", "vit"]
    money = 0

    while len(ballpit) > 0:
        draw = random.choice(ballpit)
        ballpit.remove(draw)

        if draw == "vit":
            money += 100
        else:
            money -= 100

        if money >= 0:  # stop when winning OR tied
            break

    if money > 0:
        return "win"
    elif money == 0:
        return "tie"
    else:
        return "loss"


simulations = 100000
wins = 0
losses = 0
ties = 0

for i in range(simulations):
    result = play_game()
    if result == "win":
        wins += 1
    elif result == "tie":
        ties += 1
    else:
        losses += 1

print(f"Wins: {wins}")
print(f"Ties: {ties}")
print(f"Losses: {losses}")
print(f"Win probability: {wins / simulations:.2%}")
print(f"Tie probability: {ties / simulations:.2%}")
print(f"Loss probability: {losses / simulations:.2%}")
if losses > 0:
    print(f"Ratio (wins/losses): {wins / losses:.2f}")