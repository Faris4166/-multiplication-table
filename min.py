import tkinter as tk

def show_output():
    number = int(number_input.get())
    
    output = ""
    for i in range(1, 13):
        output += str(number) + " x " + str(i)
        output += ' = ' + str(number * i) + "\n"
        
    output_label.configure(text=output)

windows = tk.Tk()
windows.title("JustPython")
windows.geometry("400x400")

title_label = tk.Label(master=windows, text="สูตรคูณแม่", font=("Arial", 16))
title_label.pack()

number_input = tk.Entry(master=windows, font=("Arial", 14))
number_input.pack()

go_button = tk.Button(master=windows, text="ได้แก่", command=show_output, font=("Arial", 14))
go_button.pack()

output_label = tk.Label(master=windows, text="", font=("Arial", 14))
output_label.pack()

windows.mainloop()