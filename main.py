from tkinter import *
import math
import numpy as np

"""functions"""


def text_display_focus_in(event):
    print("in")


def text_display_focus_out(event):
    print("out")


def key_press(event):
    if event.char == "=" or event.keysym == "Return":
        button_equal()
    


def button_click(char):
    global operate
    operate += str(char)
    text_input.set(operate)


def button_clear():
    global operate
    operate = ""
    text_input.set("")


def button_delete():
    global operate
    text = operate[:-1]
    operate = text
    text_input.set(text)


def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


def fact_func():
    global operate
    temp = str(factorial(int(operate)))
    operate = temp
    text_input.set(temp)


def trig_sin():
    global operate
    temp = str(math.sin(math.radians(int(operate))))
    operate = temp
    text_input.set(temp)


def trig_cos():
    global operate
    temp = str(math.cos(math.radians(int(operate))))
    operate = temp
    text_input.set(temp)


def trig_tan():
    global operate
    temp = str(math.tan(math.radians(int(operate))))
    operate = temp
    text_input.set(temp)


def trig_cot():
    global operate
    temp = str(1 / math.tan(math.radians(int(operate))))
    operate = temp
    text_input.set(temp)


def square_root():
    global operate
    if int(operate) >= 0:
        temp = str(eval(operate + "**(1/2)"))
        operate = temp
    else:
        temp = "ERROR"
    text_input.set(temp)


def third_root():
    global operate
    if int(operate) >= 0:
        temp = str(eval(operate + "**(1/3)"))
        operate = temp
    else:
        temp = "ERROR"
    text_input.set(temp)


def sign_change():
    global operate
    if operate[0] == "-":
        temp = operate[1:]
    else:
        temp = "-" + operate
    operate = temp
    text_input.set(temp)


def percent():
    global operate
    temp = str(eval(operate + "/100"))
    operate = temp
    text_input.set(temp)


def button_equal():
    global operate
    temp_op = str(eval(operate))
    text_input.set(temp_op)
    operate = temp_op
  


"""variables"""
sin, cos, tan = math.sin, math.cos, math.tan
log, ln = math.log10, math.log
e = math.exp
p = math.pi
E = "*10**"


calc = Tk()
calc.configure(bg="#d4a373", bd=10)
calc.title("Scientific Calculator")
buttons = {}
keys = ["7", "8", "9", "+", "6", "5", "4", "-", "1", "2", "3", "*", "0", ")", "(", "="]
operate = ""
text_input = StringVar()


text_display = Entry(
    calc,
    font=("Arial", 30),
    textvariable=text_input,
    bd=5,
    insertwidth=20,
    bg="#edf2f4",
    justify="left",
)
text_display.grid(columnspan=5, pady=15)


button_params = {
    "bd": 5,
    "fg": "#00043a",
    "bg": "#B87C4C",
    "font": ("Arial", 20),
}
button_params_main = {
    "bd": 5,
    "fg": "#00043a",
    "bg": "#ffcb69",
    "font": ("sans-serif", 20, "bold"),
}

"""buttons"""
# ---------1st row---------#
# absolute
abs_value = Button(
    calc, button_params, text="abs", command=lambda: button_click("abs(")
).grid(row=1, column=0, sticky="nsew")
# remainder
remain = Button(
    calc, button_params, text="mod", command=lambda: button_click("%")
).grid(row=1, column=1, sticky="nsew")
# integer divison
int_div = Button(
    calc, button_params, text="div", command=lambda: button_click("//")
).grid(row=1, column=2, sticky="nsew")
# factorial
factorial_btn = Button(calc, button_params, text="x!", command=fact_func).grid(
    row=1, column=3, sticky="nsew"
)
# number e
eulers_num = Button(
    calc, button_params, text="e", command=lambda: button_click(str(math.exp(1)))
).grid(row=1, column=4, sticky="nsew")

# ---------2nd row---------#
# sin
sine = Button(calc, button_params, text="sin", command=trig_sin).grid(
    row=2, column=0, sticky="nsew"
)
# cos
cosine = Button(calc, button_params, text="cos", command=trig_cos).grid(
    row=2, column=1, sticky="nsew"
)
# tan
tangent = Button(calc, button_params, text="tan", command=trig_tan).grid(
    row=2, column=2, sticky="nsew"
)
# cotan
cotangent = Button(calc, button_params, text="cot", command=trig_cot).grid(
    row=2, column=3, sticky="nsew"
)
# pi
pi_num = Button(
    calc, button_params, text="π", command=lambda: button_click(str(math.pi))
).grid(row=2, column=4, sticky="nsew")

# ---------3rd row---------#
# power 2
second_power = Button(
    calc, button_params, text="x\u00b2", command=lambda: button_click("**2")
).grid(row=3, column=0, sticky="nsew")
# power 3
third_power = Button(
    calc, button_params, text="x\u00b3", command=lambda: button_click("**3")
).grid(row=3, column=1, sticky="nsew")
# n power
n_power = Button(
    calc, button_params, text="x^n", command=lambda: button_click("**")
).grid(row=3, column=2, sticky="nsew")
# inverse power
inv_power = Button(
    calc, button_params, text="x\u207b\xb9", command=lambda: button_click("**(-1)")
).grid(row=3, column=3, sticky="nsew")
# 10 power
ten_power = Button(
    calc, button_params, text="10^x", command=lambda: button_click("10**")
).grid(row=3, column=4, sticky="nsew")

# ---------4th row---------#
# square root
square_root = Button(
    calc, button_params, text="\u00b2\u221a", command=square_root
).grid(row=4, column=0, sticky="nsew")
# third root
third_root = Button(calc, button_params, text="\u00b3\u221a", command=third_root).grid(
    row=4, column=1, sticky="nsew"
)
# n root
nth_root = Button(
    calc, button_params, text="\u221a", command=lambda: button_click("**(1/")
).grid(row=4, column=2, sticky="nsew")
# 10 log
log_base10 = Button(
    calc,
    button_params,
    text="log\u2081\u2080",
    command=lambda: button_click("log("),
).grid(row=4, column=3, sticky="nsew")
# e log
log_basee = Button(
    calc, button_params, text="ln", command=lambda: button_click("ln(")
).grid(row=4, column=4, sticky="nsew")

# ---------5th row---------#
# left parentheses
left_par = Button(
    calc, button_params, text="(", command=lambda: button_click("(")
).grid(row=5, column=0, sticky="nsew")
# right parentheses
right_par = Button(
    calc, button_params, text=")", command=lambda: button_click(")")
).grid(row=5, column=1, sticky="nsew")
# sign change
signs = Button(calc, button_params, text="\u00b1", command=sign_change).grid(
    row=5, column=2, sticky="nsew"
)
# percentage
percentage = Button(calc, button_params, text="%", command=percent).grid(
    row=5, column=3, sticky="nsew"
)
# e^x function
ex = Button(calc, button_params, text="e^x", command=lambda: button_click("e(")).grid(
    row=5, column=4, sticky="nsew"
)

# ---------6th row---------#
button_7 = Button(
    calc, button_params_main, text="7", command=lambda: button_click("7")
).grid(row=6, column=0, sticky="nsew")
button_8 = Button(
    calc, button_params_main, text="8", command=lambda: button_click("8")
).grid(row=6, column=1, sticky="nsew")
button_9 = Button(
    calc, button_params_main, text="9", command=lambda: button_click("9")
).grid(row=6, column=2, sticky="nsew")
delete_one = Button(
    calc,
    bd=5,
    fg="#000",
    font=("sans-serif", 20, "bold"),
    text="DEL",
    command=button_delete,
    bg="#9A3F3F",
).grid(row=6, column=3, sticky="nsew")

delete_all = Button(
    calc,
    bd=5,
    fg="#000",
    font=("sans-serif", 20, "bold"),
    text="AC",
    command=button_clear,
    bg="#9A3F3F",
).grid(row=6, column=4, sticky="nsew")

# ---------7th row---------#
button_4 = Button(
    calc, button_params_main, text="4", command=lambda: button_click("4")
).grid(row=7, column=0, sticky="nsew")
button_5 = Button(
    calc, button_params_main, text="5", command=lambda: button_click("5")
).grid(row=7, column=1, sticky="nsew")
button_6 = Button(
    calc, button_params_main, text="6", command=lambda: button_click("6")
).grid(row=7, column=2, sticky="nsew")
mul = Button(
    calc, button_params_main, text="*", command=lambda: button_click("*")
).grid(row=7, column=3, sticky="nsew")
div = Button(
    calc, button_params_main, text="/", command=lambda: button_click("/")
).grid(row=7, column=4, sticky="nsew")

# ---------8th row---------#
button_1 = Button(
    calc, button_params_main, text="1", command=lambda: button_click("1")
).grid(row=8, column=0, sticky="nsew")
button_2 = Button(
    calc, button_params_main, text="2", command=lambda: button_click("2")
).grid(row=8, column=1, sticky="nsew")
button_3 = Button(
    calc, button_params_main, text="3", command=lambda: button_click("3")
).grid(row=8, column=2, sticky="nsew")
add = Button(
    calc, button_params_main, text="+", command=lambda: button_click("+")
).grid(row=8, column=3, sticky="nsew")
sub = Button(
    calc, button_params_main, text="-", command=lambda: button_click("-")
).grid(row=8, column=4, sticky="nsew")

# ---------9th row---------#
button_0 = Button(
    calc, button_params_main, text="0", command=lambda: button_click("0")
).grid(row=9, column=0, sticky="nsew")
point = Button(
    calc, button_params_main, text=".", command=lambda: button_click(".")
).grid(row=9, column=1, sticky="nsew")
exp = Button(
    calc,
    button_params_main,
    text="EXP",
    font=("sans-serif", 16, "bold"),
    command=lambda: button_click(E),
).grid(row=9, column=2, sticky="nsew")
equal = Button(calc, button_params_main, text="=", command=button_equal).grid(
    row=9, columnspan=2, column=3, sticky="nsew"
)

text_display.focus_set()
# calc.bind("<FocusIn>", text_display_focus_in)
# calc.bind("<FocusOut>", text_display_focus_out)
calc.bind("<Key>", key_press)
calc.mainloop()
