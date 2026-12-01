import tkinter

button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "x"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
] # 2d list, a list of 5 lists

right_symbols = ["÷", "x", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count = len(button_values)
column_count = len(button_values[0]) #length of the first list in button_values

color_light_pink = "#F8BBD0"
color_pink = "#FF4081"
color_dark_pink = "#E91E63"
color_light_blue = "#B3E5FC"
color_white = "white"

#window
window = tkinter.Tk() #creates a window object
window.title("Calculator") #sets the title of the window
window.resizable(False, False) #prevents the window from being resized

frame = tkinter.Frame(window) #creates a frame object
label = tkinter.Label(frame, text="0", font=("Arial", 30), anchor="e", bg=color_light_pink, fg=color_white) #creates a label object

window.mainloop() #starts the window's event loop

