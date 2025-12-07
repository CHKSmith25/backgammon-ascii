# For various tests of different features

from helpers import dice_roll, display_board, check_eliminated, validate_eliminated_move, eliminated_return_move, main_game_move, get_valid_move


def display_test():

    counter_matrix = [2, 0, 0, 0, 0, -5, 0, -3, 0, 0, 0, 5,
                      -5, 0, 0, 0, 3, 0, 5, 0, 0, 0, 0, -2]

    eliminated = [0, 0]

    bear_off = [0, 0]

    display_board(counter_matrix, bear_off, eliminated)

    return


def eliminated_test():

    counter_matrix = [2, 0, 0, 0, 0, -5, 0, -3, 0, 0, 0, 5,
                      -5, 0, 0, 0, 3, 0, 5, 0, 0, 0, 0, -2]

    eliminated = [1, 0]

    bear_off = [0, 0]

    rolls = [-6, -4]

    display_board(counter_matrix, bear_off, eliminated)

    if check_eliminated(0, eliminated):
        # Check whether move possible
        rolls = validate_eliminated_move(0, counter_matrix, rolls)
        if rolls:
            # Make move to return counter to board
            counter_matrix, rolls, eliminated = eliminated_return_move(
                0, counter_matrix, rolls, eliminated)

    display_board(counter_matrix, bear_off, eliminated)

    return


def main_move_test():

    counter_matrix = [2, 0, 0, 0, 0, -5, 0, -3, 0, 0, 0, 5,
                      -5, 0, 0, 0, 3, 0, 5, 0, 0, 0, 0, -2]

    eliminated = [0, 0]

    bear_off = [0, 0]

    rolls = dice_roll(0)

    display_board(counter_matrix, bear_off, eliminated)

    counter_matrix, rolls, eliminated = main_game_move(
        0, counter_matrix, rolls, bear_off, eliminated)

    return


def get_valid_move_test():

    counter_matrix = [2, 0, 0, 0, 0, -5, 0, -3, 0, 0, 0, 5,
                      -5, 0, 0, 0, 3, 0, 5, 0, 0, 0, 0, -2]

    eliminated = [0, 0]

    bear_off = [0, 0]

    rolls = dice_roll(0)
    display_board(counter_matrix, bear_off, eliminated)

    start = 23

    move = get_valid_move(0, counter_matrix, rolls, start, 1)
    print(f"move = {move}")
    return


def reverse_matrix_test():

    counter_matrix = [2, 0, 0, 0, 0, -5, 0, -3, 0, 0, 0, 5,
                      -5, 0, 0, 0, 3, 0, 5, 0, 0, 0, 0, -2]

    home_board = counter_matrix[18:24][::-1]

    print(home_board)

    return
