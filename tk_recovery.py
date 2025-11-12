class start_game():
    def __init__(self):
        self.game_pieces = {}
        self.turn = 'X'
        self.playlog = {'X':[], 'O':[]}

    def lock_board(self):
        import tkinter as tk
        for button in range(9):
            self.game_pieces[button].config(bg="blue", fg='red')
            self.game_pieces[button].unbind("<Button-1>") 

    def change_player(self):
        if self.turn == 'X':
            self.turn = 'O'
        else:
            self.turn = 'X'

    def check_winner(self):
        import tkinter as tk
        from tkinter import messagebox
        winner = False
        if not winner:
            #Check Horizontals
            for r in range(3):
                start = r*2+r
                end = start+3
                for c in range(start,end):
                    if (self.game_pieces[c]['text'] != self.turn):
                        break
                else:
                    winner = True
                    messagebox.showinfo('Winner!',f'winner found on row {r}: {self.turn}')
                    return winner
            
        if not winner:
            #Check Verticals
            for column in range(3):
                for row in range(column, column+7, 3):
                    if (self.game_pieces[row]['text'] != self.turn):
                        break
                else:
                    winner = True
                    messagebox.showinfo('Winner!',f'winner found on column {column}: {self.turn}')
                    return winner
                
        if not winner:
            #Check Diagnals
            for button in range(0,9,4):
                if (self.game_pieces[button]['text'] != self.turn):
                    break
            else:
                winner = True
                messagebox.showinfo('Winner!',f'winner found on diagonal 1: {self.turn}')
                return winner

            for button in range(2,7,2):
                if (self.game_pieces[button]['text'] != self.turn):
                    break
            else:
                winner = True
                messagebox.showinfo('Winner!',f'winner found on diagonal 2: {self.turn}')
                return winner

        return winner

    def three_slots_each(self):
        if len(self.playlog[self.turn]) > 3:
            updated_block = self.playlog[self.turn][-4]
            self.game_pieces[updated_block].config(text = '-')

    def update_log(self, slot):
        self.playlog[self.turn].append(slot)

    def create_pieces(self, frame):
        import tkinter as tk
        from tkinter import messagebox
        def piece_selector(event):
            #check for valid play
            if event.widget['text'] == '-':
                event.widget.config(text = self.turn)
                #update a play log
                for key in self.game_pieces:
                    if self.game_pieces[key] == event.widget:
                        self.update_log(key)
                        break
                #check for three pieces
                self.three_slots_each()
                #check if game done
                game_done = False
                if (len(self.playlog['X']) + len(self.playlog['O'])) >= 5:
                    game_done = self.check_winner()
                if not game_done:
                    self.change_player()
                else:
                    self.lock_board()
            else:
                messagebox.showwarning("Error", "You cannot place there")

                
        i = 0
        for r in range(3):
            for c in range(3):
                self.game_pieces[i] = tk.Button(frame, text='-')
                self.game_pieces[i].grid(row=r, column=c, sticky="nsew")
                self.game_pieces[i].bind('<Button-1>',piece_selector)
                i += 1
                

    def create_board(self):
        import tkinter as tk
        root = tk.Tk()
        root.title("Tic-Tac-Toe")
        root.geometry("200x200")

        frame = tk.Frame(root, bg='blue')
        frame.pack( expand=True, fill='both')

        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(0, weight=1)

        frame.grid_columnconfigure(1, weight=1)
        frame.grid_rowconfigure(1, weight=1)

        frame.grid_columnconfigure(2, weight=1)
        frame.grid_rowconfigure(2, weight=1)
        
        self.create_pieces(frame)        

        root.mainloop()


if __name__ == '__main__': 
    start = start_game()
    try:
        start.create_board()
    except Exception as e:
        print(e)
