from tkinter import *
from tkinter import messagebox
import random
import pyperclip
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_list = []

    for char in range(nr_letters):
        password_list.append(random.choice(letters))

    for char in range(nr_symbols):
        password_list += random.choice(symbols)

    for char in range(nr_numbers):
        password_list += random.choice(numbers)

    random.shuffle(password_list)

    password = ""
    for char in password_list:
        password += char

    pass_entry.insert(0,password)
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website = web_entry.get()
    email = name_entry.get()
    password = pass_entry.get()

    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="Opp's",message="Fill the all Entry")
    else:
        is_ok = messagebox.askokcancel(title=website,message= f"These are detailed you entered:\n Email: {email}\n Password: {password}\nIs it ok to save")
        if is_ok:
            with open("data.txt", "a") as data_file:
                data_file.write(f"{website} | {email} | {password}\n")
                web_entry.delete(0,END)
                pass_entry.delete(0,END)

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Generator")
# window.minsize(width=600, height=600)
window.config(padx=50,pady=50)
canvas = Canvas(width=200,height=200)
p_image=PhotoImage(file="logo.png")
canvas.create_image(100,100,image=p_image)
canvas.grid(column=1,row=0)

'''Labels'''

label_website = Label(text="Website:")
label_website.grid(column=0, row=1)

label_name = Label(text="Email/Username:")
label_name.grid(column=0, row=2)

label_pass = Label(text="Password:")
label_pass.grid(column=0,row=3)

'''Entry'''

web_entry = Entry(width=35)
web_entry.grid(column=1, row=1, columnspan=2)
web_entry.focus()

name_entry = Entry(width=35)
name_entry.grid(column=1, row=2, columnspan=2)
name_entry.insert(0,"sanket@gmail.com")

pass_entry = Entry(width=35)
pass_entry.grid(column=1, row=3, columnspan=2)

'''Buttons'''

generate_pass_button = Button(text="Generate Password", command=password)
generate_pass_button.grid(column=1,row=4)

add_button = Button(text="Add", width=30, command=save)
add_button.grid(column=1,row=5, columnspan=2)




window.mainloop()