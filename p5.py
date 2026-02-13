import random
import sys

# Simple human-friendly check:
# - Host selects 5 numbers (1-99)
# - Each player gives 10 unique numbers
# - If all 5 host numbers are inside a player's 10 numbers, that player wins

def gen_host(k=5):
    return set(random.sample(range(1, 100), k))

def get_player(i, k=10):
    while True:
        try:
            s = input(f"Player {i}, enter {k} unique numbers (1-99), space-separated: ")
            vals = [int(x) for x in s.split()]
            if len(vals) != k or len(set(vals)) != k or any(x < 1 or x > 99 for x in vals):
                print(f"Invalid. Enter exactly {k} unique numbers between 1 and 99.")
                continue
            return set(vals)
        except ValueError:
            print("Invalid input. Use integers only.")

def check_players(players, host):
    # Check each player in order; first to have all host numbers wins
    for pid in sorted(players.keys()):
        if host.issubset(players[pid]):
            return pid
    return None

def main(demo=False):
    if demo:
        # demo with 3 random players
        players = {i: set(random.sample(range(1,100), 10)) for i in range(1, 4)}
        print("Demo players and their numbers:")
        for pid, nums in players.items():
            print(f" Player {pid}: {sorted(nums)}")
        host = gen_host(5)
        print(f"\nHost result set (5 numbers): {sorted(host)}")
        w = check_players(players, host)
        if w:
            print(f"\nPlayer {w} has all 5 numbers and wins!")
        else:
            print("\nNo player had all 5 numbers.")
        return

    try:
        n = int(input("Enter number of players: "))
    except ValueError:
        print("Invalid number. Exiting.")
        return

    players = {}
    for i in range(1, n+1):
        players[i] = get_player(i, 10)

    host = gen_host(5)
    print("\nHost has selected 5 numbers (result set).")
    print(f"Result set: {sorted(host)}")

    winner = check_players(players, host)
    if winner:
        print(f"\nCongratulations — Player {winner} wins by matching all 5 numbers!")
    else:
        print("\nNo winner: no player had all 5 numbers.")


if __name__ == '__main__':
    demo = len(sys.argv) > 1 and sys.argv[1].lower() == 'demo'
    main(demo)
