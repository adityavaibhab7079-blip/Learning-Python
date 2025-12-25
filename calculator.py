import tkinter

button_values=[
    ["AC","+/-","%","/"],
    ["7","8","9","×"],
    ["4","5","6","-"],
    ["1","2","3","+"],
    ["0",".","^1/2","="],
]

right_symbol=["+","*","-","+","="]
top_symbols = ["AC","+/-","%","="]

row_count = len(button_values) #5
column_count = len(button_values) #4

color_light_grey = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_grey = "#505050"
color_orange = "#FF9500"
color_white ="white"

window = tkinter.Tk()
window.title("Calculator")
window.resizable(False,False)

frame = tkinter.Frame(window)
label = tkinter.label(frame,text="0",font = ("Arial",45),background=color_black,foreground=color_white)

label.grid(row=0,column=0)

for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
        button = tkinter.Button(frame,text=value,font="Arial",30)




frame.pack()

window.mainloop()
