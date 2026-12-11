def beats(move):
    return {"R": "P", "P": "S", "S": "R"}[move]


def player(
    prev_play,
    state={
        "history": [],
        "my_moves": [],
        "quincy_seq": ["R", "R", "P", "P", "S"],
        "quincy_idx": 0,
    },
):
    if not prev_play:
        state["history"].clear()
        state["my_moves"].clear()
        state["quincy_idx"] = 0
    else:
        state["history"].append(prev_play)

    opp = state["history"]
    n = len(opp)

    if n == 0:
        guess = "R"
    else:
        # Check if opponent follows Quincy's fixed 5-move cycle
        q_seq = state["quincy_seq"]
        is_quincy = n >= 4 and all(
            opp[i] == q_seq[i % 5] for i in range(max(0, n - 5), n)
        )

        if is_quincy:
            next_q = q_seq[n % 5]
            guess = beats(next_q)
        else:
            predicted = None
            for length in (5, 4, 3, 2):
                if n > length:
                    pattern = "".join(opp[-length:])
                    counts = {"R": 0, "P": 0, "S": 0}
                    for i in range(n - length):
                        if "".join(opp[i : i + length]) == pattern:
                            nxt = opp[i + length]
                            counts[nxt] += 1
                    best_move = max(counts, key=counts.get)
                    if counts[best_move] > 0:
                        predicted = best_move
                        break

            if predicted is None:
                predicted = max(("R", "P", "S"), key=lambda m: opp.count(m))

            guess = beats(predicted)

    state["my_moves"].append(guess)
    return guess