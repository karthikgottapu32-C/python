import tkinter as tk

def click():
    print("BUTTON CLICKED")
NEON_BLUE = "\033[38;5;39;48;5;0m"
RESET="\033[0m"
root = tk.Tk()
root.geometry("300x200")

button = tk.Button(root, text="clicked", command=click)
button.pack()

root.mainloop()