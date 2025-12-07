import random

dice_ascii_blocks = {
    "top": "┌─────────┐  ",
    "empty": "│         │  ",
    "dot_left": "│  ●      │  ",
    "dot_middle": "│    ●    │  ",
    "dot_right": "│      ●  │  ",
    "dot_double": "│  ●   ●  │  ",
    "bottom": "└─────────┘  "
}

dice_keys = {
    1: ["top", "empty", "dot_middle", "empty", "bottom"],
    2: ["top", "dot_left", "empty", "dot_right", "bottom"],
    3: ["top", "dot_left", "dot_middle", "dot_right", "bottom"],
    4: ["top", "dot_double", "empty", "dot_double", "bottom"],
    5: ["top", "dot_double", "dot_middle", "dot_double", "bottom"],
    6: ["top", "dot_double", "dot_double", "dot_double", "bottom"]
}

DICE_HEIGHT = len(dice_keys[1])


def dice_roll(player: int, n=2):
    """ Generate random dice roll n times and print the results side by side. Return list on generated numbers (negative for player=0; positive for player=1) """

    # Get confirmation to roll
    while True:
        confirmation = input("Type any character to roll your dice: ")
        if confirmation:
            break

    # Generate random list of numbers from 1 to 6
    rolls = [random.randint(1, 6) for i in range(n)]

    # Print the dice from the ascii blocks and keys dictionaries
    for i in range(DICE_HEIGHT):
        for roll in rolls:
            print(dice_ascii_blocks[dice_keys[roll][i]], end="")
        print("")

    # If the player rolls a double, they get 4 moves rather than 2
    if n == 2 and rolls[0] == rolls[1]:
        rolls = rolls*2

    # Return negative numbers for player=0
    if player == 0:
        return [-x for x in rolls]
    return rolls


def first_roll():
    """ Determines who the first player is and what their first dice roll is. Returns the dice roll.
        Recursive function to repeat rolls if there is a double of the same number """

    # Roll single die for player 0
    print("---Player 0 | Black Counter---")
    p0_roll = abs(dice_roll(0, 1)[0])

    # Do same for player 1
    print("---Player 1 | White Counter---")
    p1_roll = dice_roll(1, 1)[0]

    # Player with larger roll gets the first turn. If double then re-roll.
    if p0_roll > p1_roll:
        print(f"Black Counters start with dice roll {p0_roll} and {p1_roll}")
        return [-p0_roll, -p1_roll]
    elif p1_roll > p0_roll:
        print(f"White Counters start with dice roll {p0_roll} and {p1_roll}")
        return [p0_roll, p1_roll]
    else:
        print("Draw: Players rolled same number! Let's roll again...")
        return first_roll()


def display_board(counter_matrix, bear_off, eliminated):
    """ print the backgammon board with all the pieces in their places, determined by the counter 2D matrix """

    # Print top section of board with column indicators (a-l) for navigation
    print("——————————————————————————————————————————————————————")
    print(f"      l k j i h g     f e d c b a   black bear-off: {bear_off[0]}")
    print("     ============================= ")

    # Loop through rows to print top half of the board (n=0)
    display_board_half(0, counter_matrix, eliminated)

    # Print middle row of the board (separates top and bottom halves)
    print("    |             | |             | ")

    # Loop through rows to print bottom half of the board (n=1)
    display_board_half(1, counter_matrix, eliminated)

    # Print bottom section of board with column indicators (a-l) for navigation
    print("     ============================= ")
    print(f"      m n o p q r     s t u v w x   white bear-off: {bear_off[1]}")
    print("——————————————————————————————————————————————————————")

    return


def display_board_half(n, counter_matrix, eliminated):
    """ Print half of the board with the correct counters in each position. """
    # Determine loop range depending on whether board is top or bottom half. n=0 is top | n=1 is bottom
    # Because board position indexes wrap around in anti-clockwise fashion, ranges with negative steps printing the columns
    # are required
    if n == 0:
        r = range(5)
        l = range(len(counter_matrix)//2-1, -1, -1)
    elif n == 1:
        r = range(4, -1, -1)
        l = range(len(counter_matrix)//2)
    else:
        raise Exception(
            "Error: n value for display_board_half was something other than 0 or 1")
        return

    # Factor used to distinguish between top (n=0) and bottom (n=1). If n=1 then half_factor=12
    half_factor = n*len(counter_matrix)//2

    for i in r:
        # Print side of board
        print("    |", end="")

        # Loop through column and print counter: . == empty ; o == white counter ; ● == black counter
        for j in l:
            # print middle section
            if n == 1 and j == 6 and i == 4:
                print(f" |{eliminated[1]}|", end="")
            elif n == 1 and j == 6:
                print(" | |", end="")

            # Print counter or empty space for each column, based on the counter matrix values
            # If there are more than 5 counters for a given column, represent the remainder by a number (inclusive of the space too)
            if i == 4 and counter_matrix[j+half_factor] > 5:
                print(f" {counter_matrix[j+half_factor]-4}", end="")
            elif i == 4 and counter_matrix[j+half_factor] < -5:
                print(f" {-counter_matrix[j+half_factor]-4}", end="")
            elif counter_matrix[j+half_factor] <= -i - 1:
                print(" o", end="")
            elif counter_matrix[j+half_factor] >= i + 1:
                print(" ●", end="")
            else:
                print(" .", end="")

            # print middle section
            if n == 0 and j == 6 and i == 4:
                print(f" |{eliminated[0]}|", end="")
            elif n == 0 and j == 6:
                print(" | |", end="")

        # Print side of board
        print(" |   ")

    return


# Normalisation constant for ascii lowercase
ascii_norm = 97


def get_valid_input(k):
    """ Retrieve and validate input from user to choose a position. Argument helps alternate between start or end position. """

    # if k == 0 then player is selecting a counter
    if k == 0:
        input_msg = "Select a counter position (a to x) or enter 'skip' if you can't move: "
    # if not then player is selecting where to move that counter
    elif k == 1:
        input_msg = "Select a position to move that counter to (a to x) | enter 'back' to choose a different position | or enter 'skip' if you can't move: "
    # if k == 2 (or 3) then player is black (or white) and is returning an eliminated counter
    elif k == 2:
        input_msg = "Select a counter position (x to s) to move eliminated counter to: "
    elif k == 3:
        input_msg = "Select a counter position (a to f) to move eliminated counter to: "

    while True:
        position = input(input_msg).strip().lower()
        if position == "skip" or position == "back":
            if k == 0 or k == 1:
                return position
        elif len(position) == 1:
            position = ord(position) - ascii_norm

            if k == 2:
                if position < 18 or position > 23:
                    print("Error: Please select a letter between x and s")
                    continue
            elif k == 3:
                if position < 0 or position > 5:
                    print("Error: Please select a letter between a and f")
                    continue
            else:
                if position < 0 or position > 23:
                    print("Error: Please select a letter between a and x")
                    continue
        else:
            print("Error: please input the unique letter representing the position")
            continue
        break

    return int(position)


def get_valid_position(player: int, counter_matrix, k=0):
    """ Gets input from user to select a position where they have a counter.
        Player 0 is black (negative in counter matrix) | Player 1 is white (positive in counter matrix)"""

    # Ensure player has selected a position where they have a counter.
    while True:
        start = get_valid_input(k)
        if start == 'skip':
            return start
        elif player == 0:
            if counter_matrix[start] < 0:
                break
        elif player == 1:
            if counter_matrix[start] > 0:
                break
        # Catch internal error where player is not selected properly (isn't 0 or 1)
        else:
            raise Exception(
                "Error: Invalid player selection. Player must be 0 or 1.")
            break

        print("Please select a position where you have a counter!")

    return start


def get_valid_move(player: int, counter_matrix, rolls, start, k):
    """ Takes a starting position and asks for user input for where to move to. Validates this move based on rolls.
        Returns a move: list, where the first element is the counter's starting position and the second element is how far it moves """

    # Player selects where they want to move to.
    while True:
        end = get_valid_input(k)
        if end == "skip" or end == "back":
            return end

        distance = end - start

        # Limit the distance player can move to what they have rolled
        if distance in rolls:
            if player == 0:
                # Player can only land on position with their own counters on, one that's empty,
                # or one that has a single counter from the opponent
                if counter_matrix[end] < 2:
                    break
                else:
                    print("Too many white counters in this position")
            elif player == 1:
                if counter_matrix[end] > -2:
                    break
                else:
                    print("Too many black counters in this position")
        else:
            print(
                f"Please select a position corresponding to your rolls {rolls}")
            continue

        print("Please select a valid position to move to!")

    move = [start, distance]

    return move


def make_move(player: int, counter_matrix, rolls, move, eliminated):
    """ Change the counter_matrix based on a valid move. Return updated matrix and rolls. """

    # Remove the roll from rolls
    rolls.remove(move[1])

    # move[0] is 24 or -1 if the move is returning eliminated counter back to board.
    # Depending on player, either add or take away from the starting position
    # then add or takeaway from end position
    if player == 0:
        if move[0] < 24:
            # Remove black counter from starting position
            counter_matrix[move[0]] += 1
        destination = counter_matrix[move[0] + move[1]]

        if destination == 1:
            # Eliminate white counter and replace with black counter
            counter_matrix[move[0] + move[1]] -= 2
            eliminated[player + 1] += 1
        else:
            # Add black counter to end position
            counter_matrix[move[0] + move[1]] -= 1
    else:
        if move[0] > -1:
            # Remove white counter from starting position
            counter_matrix[move[0]] -= 1
        destination = counter_matrix[move[0] + move[1]]

        if destination == -1:
            # Eliminate black counter and replace with white counter
            counter_matrix[move[0] + move[1]] += 2
            eliminated[player - 1] += 1
        else:
            # Add white counter to end position
            counter_matrix[move[0] + move[1]] += 1

    return counter_matrix, rolls, eliminated


def main_game_move(player: int, counter_matrix, rolls, bear_off, eliminated):
    """ Make a single move based on the main section of the game (not returning and eliminated counter or bearing off). 
        Return updated matrix and rolls. """

    while True:
        # Select start position
        start = get_valid_position(player, counter_matrix)
        if start == "skip":
            # Remove rolls to skip turn
            rolls = []
            return counter_matrix, rolls, eliminated

        # Select move
        move = get_valid_move(player, counter_matrix, rolls, start, 1)
        if move == 'skip':
            # Remove rolls to skip turn
            rolls = []
            return counter_matrix, rolls, eliminated
        elif move == 'back':
            # Return back to position select
            continue
        break

    # Make the move / update matrix
    counter_matrix, rolls, eliminated = make_move(
        player, counter_matrix, rolls, move, eliminated)

    # Print remaining rolls
    if rolls:
        print(f"rolls left: {[abs(roll) for roll in rolls]}")

    # Print updated board
    display_board(counter_matrix, bear_off, eliminated)

    return counter_matrix, rolls, eliminated


def check_eliminated(player: int, eliminated):
    """ If elimination is 0 then check returns false (no elimination) | If elimination is more than 0 check returns true (elimination) """

    return eliminated[player]


def validate_eliminated_move(player: int, counter_matrix, rolls):

    for roll in rolls:
        if player == 0:
            if counter_matrix[24 + roll] < 2:
                return rolls
        elif player == 1:
            if counter_matrix[roll - 1] > -2:
                return rolls

    # If no moves possible then skip turn.
    print("Sorry, there are no positions you can move to!")
    rolls = []
    return rolls


def eliminated_return_move(player: int, counter_matrix, rolls, eliminated):
    """ If player has an eliminated counter, they must return it to their corner of the board. This function moves 
        the counter to the board. Checks for whether this is possible will have already been done. """

    if player == 0:
        start = 24
    else:
        start = -1

    # Get player to choose position to move eliminated counter to and move it
    move = get_valid_move(player, counter_matrix, rolls, start, player+2)
    if move == "skip":
        rolls = []
        return counter_matrix, rolls, eliminated
    counter_matrix, rolls, eliminated = make_move(
        player, counter_matrix, rolls, move, eliminated)
    eliminated[player] -= 1

    # Print remaining rolls
    if rolls:
        print(f"rolls left: {[abs(roll) for roll in rolls]}")

    return counter_matrix, rolls, eliminated


def check_bear_off(player: int, counter_matrix):
    """ Check whether player can bear off. Return True if yes and False if no. """

    if player == 0:
        # If black player has counters anywhere from g to x, can't bear off
        for position in counter_matrix[6:24]:
            if position < 0:
                return False
    elif player == 1:
        # If white player has counters anywhere from a to r, can't bear off
        for position in counter_matrix[0:18]:
            if position > 0:
                return False

    return True


def BO_get_valid_input(k):
    """ Retrieve and validate input from user to choose a position. """

    if k == 0:
        input_msg = "Select a black counter position (f to a): "
    elif k == 1:
        input_msg = "Select a white counter position (s to x): "
    elif k == 2:
        input_msg = "Select a position to move to (f to a) | or type 'back' to select a different counter: "
    elif k == 3:
        input_msg = "Select a position to move to (s to x) | or type 'back' to select a different counter:  "

    while True:
        position = input(input_msg).strip().lower()
        if position == "back":
            return position
        if len(position) == 1:
            position = ord(position) - ascii_norm

            # Limit player counter selections to inside their home board
            if k == 0 or k == 2:
                if position < 0 or position > 5:
                    print("Error: Please select a letter between a and f")
                    continue
            elif k == 1 or k == 3:
                if position < 18 or position > 23:
                    print("Error: Please select a letter between s and x")
                    continue
        else:
            print("Error: please input the unique letter representing the position")
            continue
        break

    return int(position)


def BO_get_valid_position(player: int, counter_matrix, k=0):
    """ Gets input from user to select a position where they have a counter.
        Player 0 is black (negative in counter matrix) | Player 1 is white (positive in counter matrix)"""

    # Ensure player has selected a position where they have a counter.
    while True:
        start = BO_get_valid_input(k)
        if player == 0:
            if counter_matrix[start] < 0:
                break
        elif player == 1:
            if counter_matrix[start] > 0:
                break

        print("Please select a position where you have a counter!")

    return int(start)


def BO_get_valid_move(player: int, counter_matrix, rolls, start):
    """ Takes a starting position and asks for user input for where to move to. Validates this move based on rolls.
        Returns the destination, end, where the user wants to move the counter. """

    # Player selects where they want to move to.
    while True:
        end = BO_get_valid_input(player+2)
        if end == "back":
            return end

        distance = end - start

        # Limit the distance player can move to what they have rolled
        if distance in rolls:
            if player == 0:
                # Player can only land on position with their own counters on, one that's empty,
                # or one that has a single counter from the opponent
                if counter_matrix[end] < 2:
                    break
                else:
                    print("Too many white counters in this position")
            elif player == 1:
                if counter_matrix[end] > -2:
                    break
                else:
                    print("Too many black counters in this position")
        else:
            print(
                f"Please select a position corresponding to your rolls {rolls}")
            continue

        print("Please select a valid position to move to!")

    return int(end)


def BO_make_valid_move(player: int, counter_matrix, bear_off, eliminated, rolls):
    """ Bearing off: either bears off the piece, rejects the move or asks if you to move it """

    # Get start point from user
    start = BO_get_valid_position(player, counter_matrix, player)

    # Direct bear off if there is a roll corresponding to the position of the counter
    if player == 0 and -1 - start in rolls:
        counter_matrix, bear_off, rolls = BO_bear_off(
            player, counter_matrix, bear_off, rolls, start)
        return counter_matrix, bear_off, eliminated, rolls

    elif player == 1 and 24 - start in rolls:
        counter_matrix, bear_off, rolls = BO_bear_off(
            player, counter_matrix, bear_off, rolls, start)
        return counter_matrix, bear_off, eliminated, rolls

    # Check whether selected counter is in the highest position
    highest_check = BO_check_highest_counter(player, counter_matrix, start)

    # Check if start is lower than any of the rolls
    roll = BO_check_rolls_vs_start(player, rolls, start)

    # If counter is in the highest position and there is a roll that is higher than it, bear off
    if highest_check and roll != 7:
        counter_matrix, bear_off, rolls = BO_bear_off(
            player, counter_matrix, bear_off, rolls, start, roll)
        return counter_matrix, bear_off, eliminated, rolls

    # Either make a legal move or return error saying you must bear off using that roll
    while True:
        # Select position to move the counter to
        end = BO_get_valid_move(player, counter_matrix, rolls, start)
        if end == "back":
            # Return back to position select
            start = BO_get_valid_position(player, counter_matrix, player)
            continue

        elif player == 0 and counter_matrix[start-end-1] < 0:
            print("Error: You must use this roll to bear off")
            return BO_make_valid_move(player, counter_matrix, bear_off, eliminated, rolls)

        elif player == 1 and counter_matrix[24+start-end] > 0:
            print("Error: You must use this roll to bear off")
            return BO_make_valid_move(player, counter_matrix, bear_off, eliminated, rolls)
        break

    move = [start, end - start]

    # Make normal move
    counter_matrix, rolls, eliminated = make_move(
        player, counter_matrix, rolls, move, eliminated)

    return counter_matrix, bear_off, eliminated, rolls


def BO_check_rolls_vs_start(player: int, rolls, start):
    """ Return the smallest roll that is greater than the selected position for bearing off. """

    # Convert rolls into positive integers
    rolls = [abs(roll) for roll in rolls]

    # Initiate variable to keep track of the smallest roll
    sm_roll = 7
    for roll in rolls:
        if player == 0 and roll > start + 1 and roll < sm_roll:
            sm_roll = -roll
        elif player == 1 and roll > 24 - start and roll < sm_roll:
            sm_roll = roll

    return sm_roll


def BO_check_highest_counter(player: int, counter_matrix, start):
    """ Return True or False if the counter is the highest or not. """

    # Indirect bear off if there are no counters in any higher positions than the one selected
    if player == 0:
        for i in range(5, start, -1):
            if counter_matrix[i] < 0:
                return False
    elif player == 1:
        for i in range(18, start):
            if counter_matrix[i] > 0:
                return False

    return True


def BO_bear_off(player: int, counter_matrix, bear_off, rolls, start, roll=0):
    """ Updates and returns the matrix, bear_off and roll values after counter is selected at position=start. """

    if player == 0:
        # Remove counter
        counter_matrix[start] += 1
        # Add count to the bear_off list
        bear_off[player] += 1

        if roll:
            # If this isn't a direct bear off then need to remove the smallest roll above position
            rolls.remove(roll)
        else:
            # Else remove roll corresponding to the selected position (start)
            rolls.remove(-1-start)
    # Do same for white player
    elif player == 1:
        counter_matrix[start] -= 1
        bear_off[player] += 1
        if roll:
            rolls.remove(roll)
        else:
            rolls.remove(24-start)

    return counter_matrix, bear_off, rolls
