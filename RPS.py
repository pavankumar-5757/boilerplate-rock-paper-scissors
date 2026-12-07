
def player(prev_play, opponent_history=[], my_history=[], candidates=[]):

    counter = {
        "R": "P",
        "P": "S",
        "S": "R"
    }

    choices = ["R", "R", "P", "P", "S"]
    bots = ["quincy", "kris", "mrugesh", "abbey"]

    def predict(bot, history):

        if bot == "quincy":
            return choices[(len(history) + 1) % 5]

        if bot == "kris":
            if not history:
                return "P"
            return counter[history[-1]]

        if bot == "mrugesh":
            past = [""] + history
            last_ten = past[-10:]
            frequent = max(set(last_ten), key=last_ten.count)

            if frequent == "":
                frequent = "S"

            return counter[frequent]

        if bot == "abbey":
            past = ["R"] + history

            order = {
                "RR": 0, "RP": 0, "RS": 0,
                "PR": 0, "PP": 0, "PS": 0,
                "SR": 0, "SP": 0, "SS": 0
            }

            for i in range(1, len(past)):
                pair = past[i - 1] + past[i]
                order[pair] += 1

            last = past[-1]

            prediction = max(
                [last + "R", last + "P", last + "S"],
                key=lambda move: order[move]
            )[-1]

            return counter[prediction]

    # First game of a match
    if prev_play == "":
        opponent_history.clear()
        my_history.clear()
        candidates.clear()
        candidates.extend(bots)

        my_move = "R"
        my_history.append(my_move)
        return my_move

    # Record the opponent's latest move
    opponent_history.append(prev_play)

    # Identify the opponent using predictions made before our last move
    previous_history = my_history[:-1]

    candidates[:] = [
        bot for bot in candidates
        if predict(bot, previous_history) == prev_play
    ]

    # If identification is uncertain, retain all possible bots
    if not candidates:
        candidates.extend(bots)

    # Predict the opponent's next move
    predictions = [
        predict(bot, my_history)
        for bot in candidates
    ]

    # Choose the move that defeats the most predictions
    my_move = max(
        ["R", "P", "S"],
        key=lambda move: sum(
            counter[prediction] == move
            for prediction in predictions
        )
    )

    my_history.append(my_move)

    return my_move
