def minion_game(string):
    # your code goes here
    vowels = ('A', 'E', 'I', 'O', 'U')
    substrings = {
        "Stuart": dict(),
        "Kevin": dict()
    }
    
    for i, first_ch in enumerate(string[:]):
        for j, next_ch in enumerate(string[i:]):
            substring = string[i:i+j+1]
            player = "Stuart" if substring[0] not in vowels else "Kevin"
            if substring not in substrings[player]:
                substrings[player][substring] = 0
            substrings[player][substring] += 1
    
    a = ((k, sum(v.values())) for k, v in substrings.items())

    player, score = max(((k, sum(v.values())) for k, v in substrings.items()), key=lambda x: x[1])
    print(f"{player} {score}")
            


if __name__ == '__main__':
    s = "BANANA"
    minion_game(s)