import tkinter as tk
from tkinter import StringVar

from docutils.nodes import row

#create main window
main_window = tk.Tk()
#set up the size
main_window.geometry("312x325")
#give name
main_window.title("My Calculator")

#global variable
expression = ""
input_text = StringVar()

#create 3 function
#function to handle number/operation button click

def btn_click(item):
    global expression
    expression = expression + str(item)
    input_text.set(expression)

#function to clear the input

def btn_clear():
    global expression
    expression = ""
    input_text.set("")

#function to evaluate the expression

def btn_equal():
    global expression
    try:
        result = str(eval(expression))
        input_text.set(result)
        expression = ""

    except:
        input_text.set("Error")
        expression =  ""


#creating frames to organize the widgets
#top frame

input_frame = tk.Frame(main_window, width=300, height=50, bd=0, highlightbackground="black",
                       highlightcolor="black", highlightthickness=1)

#pact the frame using pack()
input_frame.pack(side='top')

 #create widget field
input_field = tk.Entry(input_frame, font=("Arial", 18, 'bold'), textvariable=input_text,
                        width=50, bg="#eee", justify="right")
input_field.grid(row=0, column=0)
input_field.pack(ipady=10)

#bottons frame

btn_frame = tk.Frame(main_window, width=312, height=272.5, bg="grey")
btn_frame.pack()

# the next row includes 2 bottons, clear (clear) and devide;
#create widget called btn_clearing
btn_clearing = tk.Button(btn_frame, text="Clear", fg="black", width=39, height=3, bd=0, bg="#eee",
                         cursor="hand2", command=btn_clear)
#position the button clear in the grid
btn_clearing.grid(row=0, column=0, columnspan=3, padx=1, pady= 1)

#create a button for the division operator called btn_div

btn_div = tk.Button(btn_frame, text="/", fg="black", width=10, height=3, bd=0, bg="#eee",
                    cursor="hand2", command=lambda: btn_click("/"))
#position the button div in the grid
btn_div.grid(row=0, column=3, padx=1, pady=1)

#second row includes 4 buttons 7 8 9 and multiply

tk.Button(btn_frame, text="7", fg="black", width=11, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btn_click("7")).grid(row=1, column=0, padx=1, pady=1)
tk.Button(btn_frame, text="8", fg="black", width=10, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btn_click("8")).grid(row=1, column=1, padx=1, pady=1)
tk.Button(btn_frame, text="9", fg="black", width=10, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btn_click("9")).grid(row=1, column=2, padx=1, pady=1)
tk.Button(btn_frame, text="*", fg="black", width=10, height=3, bd=0, bg="#eee",
          cursor="hand2", command=lambda: btn_click("*")).grid(row=1, column=3, padx=1, pady=1)

#third row includes 4 buttons 4 5 6 and -
tk.Button(btn_frame, text="4", fg="black", width=11, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btn_click("4")).grid(row=2, column=0, padx=1, pady=1)
tk.Button(btn_frame, text="5", fg="black", width=10, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btn_click("5")).grid(row=2, column=1, padx=1, pady=1)
tk.Button(btn_frame, text="6", fg="black", width=10, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btn_click("6")).grid(row=2, column=2, padx=1, pady=1)
tk.Button(btn_frame, text="-", fg="black", width=10, height=3, bd=0, bg="#eee",
          cursor="hand2", command=lambda: btn_click("-")).grid(row=2, column=3, padx=1, pady=1)

#fourth row includes 4 buttons 1 2 3 and  +
tk.Button(btn_frame, text="1", fg="black", width=11, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btn_click("1")).grid(row=3, column=0, padx=1, pady=1)
tk.Button(btn_frame, text="2", fg="black", width=10, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btn_click("2")).grid(row=3, column=1, padx=1, pady=1)
tk.Button(btn_frame, text="3", fg="black", width=10, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btn_click("3")).grid(row=3, column=2, padx=1, pady=1)
tk.Button(btn_frame, text="+", fg="black", width=10, height=3, bd=0, bg="#eee",
          cursor="hand2", command=lambda: btn_click("+")).grid(row=3, column=3, padx=1, pady=1)

#fifth row includes 4 buttons 0 .  and =
tk.Button(btn_frame, text="0", fg="black", width=25, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btn_click("0")).grid(row=4, column=0,columnspan= 2, padx=1, pady=1)
tk.Button(btn_frame, text=".", fg="black", width=10, height=3, bd=0, bg="#eee",
          cursor="hand2", command=lambda: btn_click(".")).grid(row=4, column=2, padx=1, pady=1)
tk.Button(btn_frame, text="=", fg="black", width=10, height=3, bd=0, bg="#eee",
          cursor="hand2", command=lambda: btn_equal()).grid(row=4, column=3, padx=1, pady=1)




main_window.mainloop()