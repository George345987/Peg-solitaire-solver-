def generate_moves(board):
    moves = []
    for i in range(len(board)):
        if i < len(board) - 2 and board[i] == 1 and board[i + 1] == 1 and board[i + 2] == 0:
            moves.append((i, i + 2))  # Right jump
        if i >= 2 and board[i] == 1 and board[i - 1] == 1 and board[i - 2] == 0:
            moves.append((i, i - 2))  # Left jump
    return moves

def apply_move(board, from_pos, to_pos):
    new_board = board[:]
    jumped = (from_pos + to_pos) // 2
    new_board[from_pos] = 0
    new_board[jumped] = 0
    new_board[to_pos] = 1
    return new_board

def display_board(board):
    print(''.join(str(x) for x in board))

def solve(board, path):
    if sum(board) == 1:  # If there's only one peg left, return the solution
        return [path]
    
    solutions = []
    for from_pos, to_pos in generate_moves(board):
        new_board = apply_move(board, from_pos, to_pos)
        new_path = path + [(from_pos, to_pos)]

        result = solve(new_board, new_path)
        solutions.extend(result)  # Collect all valid solutions
    return solutions

# ================================
# 🚀 Main Program with Retry Option
# ================================

while True:
    while True:
        user_input = input("Enter the board as a binary string (e.g., 110111): ").strip()

        if not all(c in '01' for c in user_input):
            print("❌ Input must only contain 0s and 1s.")
            continue
        if len(user_input) <= 2 or len(user_input) % 2 != 0:
            print("❌ Length must be even and greater than 2.")
            continue
        if user_input.count('0') != 1:
            print("❌ The board must contain exactly one empty spot (0).")
            continue

        break  # Input is valid


    board = [int(c) for c in user_input]

    # Print initial state
    print("\n==========================")
    print("🔹 Starting New Game")
    print("🔹 Initial Board:")
    display_board(board)

    # Print initial locations of empty cells
    empty_cells = [i for i, x in enumerate(board) if x == 0]
    print(f"🔹 Initial empty cells: {empty_cells}")
    print("==========================")

    solutions = solve(board, [])

    if solutions:
        # Display each solution with its title and move count
        for i, solution in enumerate(solutions, 1):
            print(f"\n🎯 Solution #{i}")
            
            # Process and display each move for the current solution
            final_board = board[:]
            for move in solution:
                print(f"\nMove: {move[0]} ➡ {move[1]}")
                final_board = apply_move(final_board, *move)
                display_board(final_board)
            
            print(f"\n✅ Final board for Solution #{i}:")
            display_board(final_board)
            final_positions = final_board.index(1)
            print(f"\n✅ Final peg could be at: {final_positions}")

            # Print the number of moves for the solution
            print(f"🔹 Number of moves: {len(solution)}")
    else:
        print("\n❌ Not solvable.")

    again = input("\n🔁 Do you want to try another board? (y/n): ").strip().lower()
    if again != 'y':
        print("👋 Goodbye!")
        break
