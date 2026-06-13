# import tkinter as tk #for graphical
# from tkinter import messagebox#a part of tkinter that lets you show pop‑up messages (like “Player X wins!”).

# def checkwinner():
#     for combo in [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]:#possible conditon 
#         if buttons[combo[0]]["text"] == buttons[combo[1]]["text"] == buttons[combo[2]]["text"]!="":#if anyone of them matches user'll win
#             buttons[combo[0]].config(bg = "green")
#             buttons[combo[1]].config(bg = "green")
#             buttons[combo[2]].config(bg = "green")
#             messagebox .showinfo("Tic-Tac-Toe",f"player {buttons[combo[0]]["text"]} win!")
#             root.quit() # closes the game window.
# def buttonClick(index):
#     if buttons[index]["text"] == "" and not winner:
#         buttons[index]["text"] = currentPlayer
#         checkwinner()
#         togglePlayer()
# def togglePlayer():
#     global currentPlayer
#     currentPlayer = "X" if currentPlayer =="O" else "O"
#     label.config(text = f"Player {currentPlayer}'s turn ") 
# root = tk.Tk()
# root.title("Tic -Tac -Toe")
# buttons = [tk.Button(root ,text = " ",font = ("normal",25),width=2,height = 2,command = lambda i = i:buttonClick(i)) for i in range(9)] 
# for i ,button in enumerate(buttons): 
#         button.grid (row = i//3 ,column = i%3)
#         currentPlayer = "X"
#         winner = False
#         label = tk.Label(root ,text = f"player {currentPlayer}'s turn" ,font = ("normal",16))
#         label.grid(row = 3 ,column = 0 ,columnspan = 3)
# root.mainloop()        



# import tkinter as tk
# from tkinter import messagebox

# def checkwinner():
#     for combo in [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]:
#         if buttons[combo[0]]["text"] == buttons[combo[1]]["text"] == buttons[combo[2]]["text"] != "":
#             buttons[combo[0]].config(bg="green")
#             buttons[combo[1]].config(bg="green")
#             buttons[combo[2]].config(bg="green")
#             messagebox.showinfo("Tic-Tac-Toe", f"Player {buttons[combo[0]]['text']} wins!")
#             root.quit()
#             return True   # indicate a win happened
#     return False          # no winner yet

# def buttonClick(index):
#     global currentPlayer, game_over
#     # Only allow click if button is empty AND game is not over
#     if buttons[index]["text"] == "" and not game_over:
#         buttons[index]["text"] = currentPlayer
#         # Check for win after placing mark
#         if checkwinner():
#             game_over = True
#         else:
#             # No winner: switch players
#             togglePlayer()

# def togglePlayer():
#     global currentPlayer
#     currentPlayer = "X" if currentPlayer == "O" else "O"
#     label.config(text=f"Player {currentPlayer}'s turn")

# # Create main window
# root = tk.Tk()
# root.title("Tic-Tac-Toe")

# # Create 9 buttons
# buttons = []
# for i in range(9):
#     btn = tk.Button(root, text="", font=("normal", 25), width=2, height=2,
#                     command=lambda i=i: buttonClick(i))
#     btn.grid(row=i//3, column=i%3)
#     buttons.append(btn)

# # Game state
# currentPlayer = "X"
# game_over = False   # renamed from 'Winner' to avoid confusion

# # Label to show turn
# label = tk.Label(root, text=f"Player {currentPlayer}'s turn", font=("normal", 16))
# label.grid(row=3, column=0, columnspan=3)

# root.mainloop()


# #Simple calculator
# def additon(x,y):
#     return x+y
# def subtraction(x,y):
#     return x-y
# def multiplication(x,y):
#     return x*y
# def division(x,y):
#     return x/y
# print("Simple Calculator with function****")
# print("1 ADDITION")
# print("2 SUBTRACTION")
# print("3 MULTIPLICATION")
# print("4 DIVISION")
# while True:
#     user = (input("Entert your choice among (1 / 2 / 3 / 4) -"))
#     if user in ("1", "2", "3", "4"):
#         x = int(input("Enter the value of X ="))
#         y = int(input("Entert the value of  Y ="))
#     else:
#         print("gone wrong")
#     if user == "1":
#             print(f"addition of {x} and {y} is {additon(x,y)}")
#     elif user == "2":
#             print(f"subtraction of {x} and {y} is {subtraction(x,y)}")
#     elif user == "3":
#             print(f"multiplication of {x} and {y} is {multiplication(x,y)}")
#     elif user == "4":
#             print(f"division of {x} and {y} is {division(x,y)}")
#     else:
#             print("Something went wrong ")
#     nextCalculation = input("next calculation (yes /no)")
#     if nextCalculation == "no":
#         break
#     else:
#         print("completed")


#digital clock
import tkinter as tk
from time import strftime  # समय (time) और तारीख (date) को अलग-अलग फॉर्मेट में दिखाने के लिए।
root = tk.Tk() #window
root.title("this is a digital clock !")
#to update time and  date function
def time():#it'll update the time
    string = strftime("%H : %M : %S %p \n %d- %m-%Y %z \n%a %A \n%b %B %c %I") 
#H-> hour #M->minutes
#S->second #p->pm/am Y->year m->month d->date
    label.config(text = string)
    #config is used to change the properties of widget of earlier font, text size etc.हर सेकंड label के अंदर का text बदलता है
    label.after(1000,time)#time and function 
#will be update about current times
label = tk.Label(root, text="this is me" , font=("arial MS",50,"bold"),background="blue",foreground= "pink")#Label is a chiz (widget) of tk module i.e used to show image or text
label.pack(anchor= "nw")
time()#call it once and it'll run itself everysecond
root.mainloop() # loop and the clock will continously execute and remains open the window 

# # A Calculator
# print("A addition")
# print("B subtraction")
# print("C multiplication")
# print("D division")
# print("F modulus")
# print("E exit")
# while True:
#     userWants = input("Which operation do you want to do? ")
#     if userWants == "E":
#         print("I don't want to do calculation right now!")
#         break
#     else:
#         print("do the calculation")
        
#         num1 = int(input("enter the 1st number -"))
#         num2 = int(input("Enter the 2nd number -"))
#         if userWants == "A":
#             print(f"{num1} + {num2} = {num1 + num2}")
#         elif userWants == "B":
#             print(f"{num1} - {num2} = {num1 - num2}")
#         elif userWants =="C":
#             print(f"{num1} * {num2} = {num1 * num2}")
#         elif userWants == "D":
#             if num2 == 0:
#                 print("Enter a valid number ")
#             else:
#                 print(f"{num1} / {num2} = {num1 / num2}")
#         elif userWants == "F":
#             print(f"{num1} % {num2} = {num1} % {num2}")      
#         else:
#             print("something went wrong")     


#Text editor app
# import tkinter as tk
# from tkinter import filedialog,messagebox

# #make a fun when the user wants to make a file then the textfile should be empty so del() method of text widget
# def newFile():
#     text:del(1.0 ,tk.END)

# #make a fun when user wants to do some work like add edit 
# def openFile():
#     filePath = filedialog.askopenfile(defaultextension= ".txt",filetypes= [("Text files" ,"*.txt")])    
#     #askopenfile asks for the filename to open & return an opened file
#     if filePath:
#         with open (filePath,"r") as file:
#             text.delete(1.0, tk.END)
#             text.insert(tk.END,file.read())
# #a fun when the user wants to save the file take the path from filedlog and save the content
# def saveFile():
#     filePath = filedialog.asksaveasfilename(defaultextension=".txt" ,filetypes=["Text files","*.txt"])
#     if filePath:
#         with open (filePath ,"w") as file:
#             file .write(text.get (1.0 ,tk.END))
#             messagebox.showinfo("Info","file saves successfully")
#             #a root window
#             root = tk.Tk()
#             root.title("this is my simple text editor")
#             root.geometry("800 X 600")
# menu = tk.Menu(root)
# root.config(menu= menu) 
# file_menu =tk.Menu(menu)
# menu.add_cascade(label="file",menu=file_menu)
# file_menu.add_command(label="New",command=newFile) 
# file_menu.add_command(label="Open",command= openFile)
# file_menu.add_command(label="Save" ,command=saveFile)
# file_menu.add_separator()
# file_menu.add(label = "Exit" ,command = root.quit)

# #make a text widget in this user can write anything
# text =tk.Text(root,wrap=tk.WORD,font=("Helvetica" ,12),fg="red")
# text.pack(expand=tk.YES,fill=tk.BOTH)
# root.mainloop()