# import the modules
import tkinter
import random

# list of possible colours
colours = ['Red','Blue','Green','Pink','Black',
'Yellow','Orange','White','Purple','Brown']

score = 0
# the game time left, initially 120 seconds.
timeleft = 120

# function that will start the game
def startGame(event):
    global timeleft
    if timeleft == 120:  # start game only if full time
        countdown()
    nextColour()

# Function to choose and display the next colour
def nextColour():
    global score
    global timeleft
    if timeleft > 0:
        e.focus_set()
        # check if the entered colour is correct
        if e.get().lower() == colours[1].lower():
            score += 2  # đúng +2 điểm
        elif e.get() != '':
            score -= 1  # sai -1 điểm
        # clear the entry box
        e.delete(0, tkinter.END)
        # shuffle colours
        random.shuffle(colours)
        # update the colour text and its color
        label.config(fg=str(colours[1]), text=str(colours[0]))
        # update score display
        scoreLabel.config(text="Score: " + str(score))

# Countdown timer function
def countdown():
    global timeleft
    if timeleft > 0:
        timeleft -= 1
        timeLabel.config(text="Time left: " + str(timeleft))
        # call countdown again after 1 second
        timeLabel.after(1000, countdown)

# Driver code
root = tkinter.Tk()
root.title("COLORGAME")
root.geometry("375x200")

# Instructions label
instructions = tkinter.Label(root, text="Type in the colour of the words, not the word text!", font=('Helvetica', 12))
instructions.pack()

# Score label
scoreLabel = tkinter.Label(root, text="Press Enter to start", font=('Helvetica', 12))
scoreLabel.pack()

# Time left label
timeLabel = tkinter.Label(root, text="Time left: " + str(timeleft), font=('Helvetica', 12))
timeLabel.pack()

# Label for displaying colours
label = tkinter.Label(root, font=('Helvetica', 60))
label.pack()

# Text entry box
e = tkinter.Entry(root)
e.pack()
e.focus_set()

# Bind Enter key to startGame
root.bind('<Return>', startGame)

# Start GUI loop
root.mainloop()
