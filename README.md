Analysis and Design of algorithms 

The two files are the same but different VALIDATIONS.

Development of the peg solitaire solver needs several key assumptions to achieve proper
meaningful output. The binary string program input contains two possible characters: '0' defines
empty cells and '1' indicates occupied cells. OG34 will work as an input to the peg solitaire solver
because it contains precisely a single '0' to mark the beginning position's only empty space. A
board with an even number of cells exceeding two needs to be employed because it enables
symmetric and solvable gameplay. The verification system verifies both trivial and unsolvable
board configurations immediately before starting the solution process. The linear representation
format of the board enables left-right movement logic simplification because it represents all
configurations along one dimension. The game accepts moves that enable a peg to jump between
adjacent pegs into open spaces located two positions beyond the jump in order to recreate the
standard peg solitaire gameplay in a linear format.
