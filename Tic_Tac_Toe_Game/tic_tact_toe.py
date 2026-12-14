class TicTacToe:
    def __init__(self):
        self.tic_tac_list = [[1,2,3], [4,5,6], [7,8,9]]
        self.tic_tac_list_map = {1: (0,0), 2: (0,1), 3: (0,2), 4: (1,0), 5: (1,1), 6: (1,2), 7: (2,0), 8: (2,1), 9: (2,2)}

    def display(self):
        print(f"_{self.tic_tac_list[0][0]}_|_{self.tic_tac_list[0][1]}_|_{self.tic_tac_list[0][2]}_")
        print(f"_{self.tic_tac_list[1][0]}_|_{self.tic_tac_list[1][1]}_|_{self.tic_tac_list[1][2]}_")
        print(f" {self.tic_tac_list[2][0]} | {self.tic_tac_list[2][1]} | {self.tic_tac_list[2][2]} ")
    
    def play(self):
        self.display()
        keep_playing = True
        current_player = 2
        while keep_playing:
            current_player = 1 if current_player == 2 else 2
            print(f"Player {current_player} chance :", end=" ")
            selection = int(input())
            self.tic_tac_list[self.tic_tac_list_map[selection][0]][self.tic_tac_list_map[selection][1]] = 'O' if current_player == 2 else 'X'
            self.display()
            result_list = self.validate_result()
            if result_list[0]:
                if result_list[1]:
                    print(f"Player {result_list[2]} won !!")
                else:
                    print("It's a draw !!")
                break
                

    def validate_result(self):
        stop_game = False
        result = None
        player_won = None
        if (self.tic_tac_list[0][0] == self.tic_tac_list[0][1] == self.tic_tac_list[0][2]) or \
            (self.tic_tac_list[1][0] == self.tic_tac_list[1][1] == self.tic_tac_list[1][2]):
            result = "Winner"

        return stop_game, result, player_won




if __name__ == "__main__":
    game = TicTacToe()
    game.play()