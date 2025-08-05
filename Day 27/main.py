import tkinter

window = tkinter.Tk()
window.title("Miles to KM")
window.minsize(width=300,height=300)
window.config(padx=50,pady=50)
KM = 0

# Button
def button_clicked():
    user_miles = float(miles.get())
    converted_km = (user_miles*1.609)
    km_label.config(text=converted_km)

# Entry
miles = tkinter.Entry()
miles.grid(column=1,row=0)


miles_label = tkinter.Label(text="Miles",font=("Arial",12,"normal"))
miles_label.grid(column=2,row=0)
miles_label.config(padx=10,pady=10)

equal_label = tkinter.Label(text="is equal to",font=("Arial",12,"normal"))
equal_label.grid(column=0,row=1)
equal_label.config(padx=10,pady=10)

km_label = tkinter.Label(text=f"{KM}",font=("Arial",12,"normal"))
km_label.grid(column=1,row=1)
km_label.config(padx=10,pady=10)

km = tkinter.Label(text="KM",font=("Arial",12,"normal"))
km.grid(column=2,row=1)
km.config(padx=10,pady=10)

button = tkinter.Button(text="Calculate",command=button_clicked)
button.grid(column=1,row=2)




window.mainloop()
