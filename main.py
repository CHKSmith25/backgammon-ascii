from helpers import dice_roll, first_roll, display_board, check_eliminated, validate_eliminated_move, eliminated_return_move, main_game_move, check_bear_off, BO_make_valid_move


def main():

    # Starting board | Counter count: positive is white, negative is black
    # Each element corresponds to a position on the board from a (0) to x (23)
    counter_matrix = [2, 0, 0, 0, 0, -5, 0, -3, 0, 0, 0, 5,
                      -5, 0, 0, 0, 3, 0, 5, 0, 0, 0, 0, -2]

    # Initiate burn-off for player 0 and 1. At end game, players will burn-off their counters into these counters
    bear_off = [0, 0]

    # If opposing player has managed to eliminate a counter off the board, this keeps track.
    eliminated = [0, 0]

    # Do the first rolls
    rolls_start = first_roll()
    if rolls_start[0] < 0:
        count = 0
    else:
        count = 1

    # Take the first turn based on both of the first rolls
    counter_matrix, bear_off, eliminated = take_turn(
        count, counter_matrix, rolls_start, bear_off, eliminated)

    count += 1

    # Take next turn & loop through until winner
    while True:
        # Alternate between players and print who's turn it is
        player = count % 2
        print(f"---Player {player}'s Turn---")

        # Roll dice
        rolls = dice_roll(player)

        # Take turn
        counter_matrix, bear_off, eliminated = take_turn(
            player, counter_matrix, rolls, bear_off, eliminated)

        # Check if player has won
        if check_winner(player, bear_off):
            break

        count += 1

    # Declare winner
    print(f"Player {player} Wins!")

    return


def take_turn(player: int, counter_matrix, rolls, bear_off, eliminated):
    """ Takes a turn for a player and returns the counter matrix, bear_off counts and eliminated counter counts.
        Loops while player still has rolls and player either returns eliminated counter, bears off or takes a normal legal move. """

    display_board(counter_matrix, bear_off, eliminated)

    # while True
    while rolls:

        # Check eliminated
        if check_eliminated(player, eliminated):
            # Check whether move possible
            rolls = validate_eliminated_move(player, counter_matrix, rolls)
            if rolls:
                # Make move to return counter to board
                counter_matrix, rolls, eliminated = eliminated_return_move(
                    player, counter_matrix, rolls, eliminated)
                # Print remaining rolls
                if rolls:
                    print(f"Rolls left: {[abs(roll) for roll in rolls]}")

                display_board(counter_matrix, bear_off, eliminated)
                continue

        # Check bear off
        elif check_bear_off(player, counter_matrix):
            # Make bear off move
            counter_matrix, bear_off, eliminated, rolls = BO_make_valid_move(
                player, counter_matrix, bear_off, eliminated, rolls)

            # Print rolls left
            if rolls:
                print(f"rolls left: {[abs(roll) for roll in rolls]}")

            # Display updated board
            display_board(counter_matrix, bear_off, eliminated)

            # Loop again if there are still rolls left to use
            continue
        else:
            # Make regular turn
            counter_matrix, rolls, eliminated = main_game_move(
                player, counter_matrix, rolls, bear_off, eliminated)
            continue

    return counter_matrix, bear_off, eliminated


def check_winner(player: int, bear_off):
    """ Checks whether a player has won by checking the burn-off count. Returns True if player has won """
    if bear_off[player] == 15:
        return True
    return False


if __name__ == "__main__":
    main()
