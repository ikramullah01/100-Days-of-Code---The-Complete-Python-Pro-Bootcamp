from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json

# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']


    password_list = [random.choice(letters) for _ in range(random.randint(8, 10))]
    password_list += [random.choice(symbols) for _ in range( random.randint(2, 4))]
    password_list += [random.choice(numbers) for _ in range( random.randint(2, 4))]
    random.shuffle(password_list)

    password = "".join(password_list)
    password_input.delete(0,END)
    password_input.insert(0,password)
    pyperclip.copy(password)

# ---------------------------- SEARCH ------------------------------- #
def search():
    website = website_input.get()
    try:
        with open("data.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        messagebox.showinfo(title="Oops", message="No data file found!")
    else:
        try:
            messagebox.showinfo(title=website, message=f"Email:{data[website]["email"]} \n Password: {data[website]["password"]}")
        except KeyError:
            messagebox.showinfo(title="Oops", message=f"The website: {website} is not found")


# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_password():
    website = website_input.get()
    email = email_input.get()
    password = password_input.get()

    new_data = {
        website:{
            "email":email,
            "password":password
        }
    }

    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="Oops",message="Please don't leave any fields empty!")
    else:
        try:
            with open("data.json","r") as file:
                data = json.load(file)
                data.update(new_data)
        except FileNotFoundError:
            with open("data.json", "w") as file:
                json.dump(new_data, file, indent=4)
        else:
            with open("data.json","w") as file:
                json.dump(data,file,indent=4)
        finally:
            # clear the fields
            website_input.delete(0,END)
            password_input.delete(0,END)

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50,pady=50)

canvas = Canvas(width=200,height=200)
image_file = PhotoImage(file="logo.png")
canvas.create_image(100,100,image=image_file)
canvas.grid(column=1,row=0,sticky=EW)

# Labels
website_label = Label(text="Website:")
website_label.grid(column=0,row=1,sticky=EW)
website_label.config(padx=5,pady=10)
email_label = Label(text="Email/Username:")
email_label.grid(column=0,row=2,sticky=EW)
email_label.config(padx=5,pady=10)
password_label = Label(text="Password:")
password_label.grid(column=0,row=3,sticky=EW)
password_label.config(padx=5,pady=10)

# Entries
website_input = Entry(width=21)
website_input.grid(column=1,row=1,sticky=EW)
website_input.focus()
email_input = Entry(width=35)
email_input.grid(column=1,row=2,columnspan=2,sticky=EW)
email_input.insert(0,"ikramullah0024@gmail.com")
password_input = Entry(width=21)
password_input.grid(column=1,row=3,sticky=EW)

# Buttons
generate_button = Button(text="Generate Password",command=generate_password)
generate_button.grid(column=2,row=3,sticky=EW)
add_button = Button(text="Add",width=35,command=save_password)
add_button.grid(column=1,row=4,columnspan=2,sticky=EW)
search_button = Button(text="Search",width=8,command=search)
search_button.grid(column=2,row=1,sticky=EW)

window.mainloop()