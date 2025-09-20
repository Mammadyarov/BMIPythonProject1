import tkinter

window=tkinter.Tk()
window.title("BMI")
window.minsize(width=200,height=200)

#label
my_label=tkinter.Label(text="BMI",font=("Arial",20,"bold"))
my_label.pack()

#Weigth
def only_numbers(char):
    return char.isdigit() or char == "."  

vcmd = (window.register(only_numbers), "%S")
my_label_Weight=tkinter.Label(text="Enter You Weight(kg)",font=("Arial",10,"normal"))
my_label_Weight.pack()
my_weight_entry=tkinter.Entry(width=15,validate="key",validatecommand=vcmd)
my_weight_entry.pack()
#Height
my_label_Height=tkinter.Label(text="Enter You Height (cm)",font=("Arial",10,"normal"))
my_label_Height.pack()
my_Height_entry=tkinter.Entry(width=15,validate="key",validatecommand=vcmd)
my_Height_entry.pack()


#button

def click_button():
    user_input_weight=float(my_weight_entry.get())
    user_input_height=float(my_Height_entry.get())
    x=user_input_weight/(user_input_height*2)
    if 0<x<18.5:
        my_label_finsh.config(text=f"BMI:{x:.2f},Underweight",font=("Arial",10,"normal"))
    elif 18.5<=x<24.9:
        my_label_finsh.config(text=f"BMI:{x:.2f},Normal",font=("Arial",10,"normal"))
    elif 25<=x<29.9:
        my_label_finsh.config(text=f"BMI:{x:.2f},Overweight",font=("Arial",10,"normal"))
    elif 30<=x<34.9:
        my_label_finsh.config(text=f"BMI:{x:.2f},Obesity(1st Class)",font=("Arial",10,"normal"))
    elif 35<=x<39.9:
        my_label_finsh.config(text=f"BMI:{x:.2f},Obesity(2nd Class)",font=("Arial",10,"normal"))
    else:
        my_label_finsh.config(text=f"BMI:{x:.2f},Obesity(3rd Class)", font=("Arial", 10, "normal"))



#Calculate
my_calculate=tkinter.Button(text="Calculate",width=10,command=click_button)
my_calculate.pack()

#Finish
my_label_finsh=tkinter.Label(text="",font=("Arial",10,"normal"))
my_label_finsh.pack()







window.mainloop()