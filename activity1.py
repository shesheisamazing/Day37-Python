from tkinter import *
window = Tk()
window.title("Event handler")
window.geometry("100x100")
def keypress(event):
    print(event.char)
window.bind("<Key>", keypress) 
def handleClick(event):
    print("\nThe button has been clicked")
button = Button(text="click me")
button.pack()
button.bind("<Button-1>", handleClick)
window.mainloop()


