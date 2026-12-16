import re

class TicTacToe:
    def __init__(self):
        self.tic_tac_list = [[1,2,3], [4,5,6], [7,8,9]]
        self.tic_tac_list_map = {1: (0,0), 2: (0,1), 3: (0,2), 4: (1,0), 5: (1,1), 6: (1,2), 7: (2,0), 8: (2,1), 9: (2,2)}
        self.to_win = [[(0,0), (0,1), (0,2)], [(1,0), (1,1), (1,2)], [(2,0), (2,1), (2,2)],
                       [(0,0), (1,0), (2,0)], [(0,1), (1,1), (2,1)], [(0,2), (1,2), (2,2)],
                       [(0,0), (1,1), (2,2)], [(0,2), (1,1), (2,0)]
                       ]
        self.inputs_selected = []

    def display(self):
        print(f"_{self.tic_tac_list[0][0]}_|_{self.tic_tac_list[0][1]}_|_{self.tic_tac_list[0][2]}_")
        print(f"_{self.tic_tac_list[1][0]}_|_{self.tic_tac_list[1][1]}_|_{self.tic_tac_list[1][2]}_")
        print(f" {self.tic_tac_list[2][0]} | {self.tic_tac_list[2][1]} | {self.tic_tac_list[2][2]} ")
    
    def validate_input(self, selection):
        if (selection in self.inputs_selected) or not selection.isdigit() or (int(selection) > 9) or (int(selection) < 1):
            return False
        else:
            self.inputs_selected.append(selection)
            return True

    
    def play(self):
        self.display()
        keep_playing = True
        current_player = 2
        change_player_turn = True
        while keep_playing:
            if change_player_turn:
                current_player = 1 if current_player == 2 else 2
            print(f"Player {current_player} chance :", end=" ")
            selection = input()
            if self.validate_input(selection):
                selection = int(selection)
                self.tic_tac_list[self.tic_tac_list_map[selection][0]][self.tic_tac_list_map[selection][1]] = 'O' if current_player == 2 else 'X'
                self.display()
                result_list = self.validate_result()
                if result_list[0]:
                    if result_list[2]:
                        print(f"Player {result_list[2]} won !!")
                    else:
                        print("It's a draw !!")
                    break
                change_player_turn = True
            else:
                print("Invalid input selection !!")
                change_player_turn = False
                

    def validate_result(self):
        stop_game = False
        result = None
        player_won = None
        for match_list in self.to_win:
            if (self.tic_tac_list[match_list[0][0]][match_list[0][1]] == self.tic_tac_list[match_list[1][0]][match_list[1][1]] == self.tic_tac_list[match_list[2][0]][match_list[2][1]]):
                result = "Winner"
                stop_game = True
                player_won = '1' if self.tic_tac_list[match_list[0][0]][match_list[0][1]] == 'X' else '2'


        if all([True if str(i) in self.inputs_selected else False for i in range(1, 10)]):
            stop_game = True
            result = "Draw"
        return stop_game, result, player_won




if __name__ == "__main__":
    game = TicTacToe()
    game.play()