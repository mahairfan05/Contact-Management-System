import tkinter as tk
from tkinter import ttk, messagebox
import os
from datetime import datetime
import smtplib
from tkinter import simpledialog

from pyparsing import alphanums

CONTACTS_FILE="contacts.txt"
contacts=[]


def load_contacts():
    global contacts
    contacts = []
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 7:
                    contacts.append(parts)



def save_contacts():
    with open(CONTACTS_FILE, "w") as file:
        for contact in contacts:
            file.write(",".join(contact) + "\n")


def refresh_tree():
    for item in tree.get_children():
        tree.delete(item)
    for contact in contacts:
        tree.insert("", "end", values=contact)



def clear_entries():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)
    birthday_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
# for i in range(len(contact):
# i.split(" ")


def emailsend():
    sender_email = sender_entry.get()
    s1 = password_entry.get()
    receiver_email = receiver_entry.get()
    subject = subject_entry.get()
    content = content_text.get("1.0", tk.END).strip()

    if not sender_email or not s1 or not receiver_email or not subject or not content:
        messagebox.showerror("Error", "All fields are required.")
        return


    try:
        portal = "smtp.gmail.com"
        connection = smtplib.SMTP(portal, 587)
        connection.starttls()
        connection.login(sender_email, s1)
        message = f"Subject: {subject}\n\n{content}"

        connection.sendmail(sender_email, receiver_email, message)
        connection.quit()
        messagebox.showinfo("Success", "Email sent successfully.")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to send email:\n{e}")

def increase_id():
    if len(contacts)==0:
        return 1
    else:
        id = [int(c[0]) for c in contacts]
        return max(id) + 1

def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()
    address = address_entry.get()
    birthday = birthday_entry.get()
    category = category_entry.get()
    if not name or not phone:
        messagebox.showerror("Error", "Name and phone are required details")
        clear_entries()
    elif type(phone) ==alphanums:
        messagebox.showerror("Error","Phone Number must be alphabetical")
        clear_entries()
    else:
        contact_id = str(increase_id())
        contacts.append([contact_id, name, phone, email, address, birthday, category])
        save_contacts()
        refresh_tree()
        clear_entries()

def prompt_update_by_id():
    id_win=tk.Toplevel(root)
    id_win.title("Enter ID to Update")
    id_win.geometry("300x150")
    tk.Label(id_win, text="Enter Contact ID to Update:").pack(pady=10)
    id_entry = tk.Entry(id_win)
    id_entry.pack(pady=5)
    def submit_id():
        contact_id = id_entry.get()
        id_win.destroy()
        update_contact(contact_id)
    tk.Button(id_win, text="Submit", command=submit_id).pack(pady=10)

def update_contact(contact_id):
    i=0
    found=False
    for contact in contacts:
        if contact[0]==contact_id:
            name_=name_entry.get()
            ph_=phone_entry.get()
            email__=email_entry.get()
            adres_=address_entry.get()
            bd_=birthday_entry.get()
            cat_=category_entry.get()
            if name_=="" or ph_=="":
                messagebox.showerror("Error", "Name and phone are required")
                return
            contacts[i]=[contact_id, name_, ph_, email__, adres_, bd_, cat_]
            save_contacts()
            refresh_tree()
            clear_entries()
            messagebox.showinfo("Success", "Contact updated successfully!")
            found=True
            break
        i+=1
    if not found:
        messagebox.showerror("Error", "Contact ID not found.")

def delete_contact():
    select_cont=tree.selection()
    if select_cont==():
        messagebox.showwarning("Warning", "No contact selected")
        return
    item=select_cont[0]
    print(item)
    values=tree.item(item)['values']
    print(values)
    contact_id=str(values[0])
    global contacts
    undel_cont=[]
    for contact in contacts:
        if contact[0]!=contact_id:
            undel_cont.append(contact)
    contacts=undel_cont
    save_contacts()
    refresh_tree()

def birthdays_reminders():
    today = datetime.now().strftime("%d-%m")
    birthday_names=[  ]
    for contact in contacts:
        try:
            contact_birthday = datetime.strptime(contact[5], "%Y-%m-%d").strftime("%d-%m")
            if contact_birthday == today:
                birthday_names.append(contact[1])
        except ValueError:
            continue

    if not birthday_names:
        messagebox.showinfo("BIRTHDAY REMINDER", "No Birthday today")
    elif len(birthday_names) > 1:
        messagebox.showinfo("BIRTHDAY REMINDERS",
                            f"{today} IS THE BIRTHDAY OF {len(birthday_names)} PEOPLE: {', '.join(birthday_names).upper()}")
    else:
        messagebox.showinfo("BIRTHDAY REMINDER",f"WISH {birthday_names[0].upper()} A HAPPY BIRTHDAY ! ")

def search_contacts():
    tofind_=search_entry.get().lower()
    print(tofind_)
    j=[]
    for i in contacts:
        nam_=i[1].lower()
        ph_=i[2].lower()
        if tofind_ in nam_ or tofind_ in ph_:
            j.append(i)
    refresh_tree_with_filtered(j)

def refresh_tree_with_filtered(j):
    for item in tree.get_children():
        tree.delete(item)
    for contact in j:
        tree.insert("", "end", values=contact)


def show_all_contacts():
    refresh_tree()


messagebox.showinfo("WELCOME TO CMS","BREACH PROTECTION GUARANTEED")
j = 12345
n = simpledialog.askinteger("Authentication", "Enter 5-digit passcode:")
if n == j:
    root = tk.Tk()
    root.title("Contact List App")
    root.geometry("1100x600")

    load_contacts()

    root.after(100, birthdays_reminders)

    notebook = ttk.Notebook(root)
    notebook.pack(fill='both',expand=True)

    email_frame = ttk.Frame(notebook)
    notebook.add(email_frame, text='Send Email')

    ttk.Label(email_frame, text="Sender Email:").grid(row=0, column=0, sticky='e', padx=10, pady=5)
    sender_entry = ttk.Entry(email_frame, width=40)
    sender_entry.grid(row=0, column=1, padx=10, pady=5)

    ttk.Label(email_frame, text="Password:").grid(row=1, column=0, sticky='e', padx=10, pady=5)
    password_entry = ttk.Entry(email_frame, width=40, show="*")
    password_entry.grid(row=1, column=1, padx=10, pady=5)

    ttk.Label(email_frame, text="Receiver Email:").grid(row=2, column=0, sticky='e', padx=10, pady=5)
    receiver_entry = ttk.Entry(email_frame, width=40)
    receiver_entry.grid(row=2, column=1, padx=10, pady=5)

    ttk.Label(email_frame, text="Subject:").grid(row=3, column=0, sticky='e', padx=10, pady=5)
    subject_entry = ttk.Entry(email_frame, width=40)
    subject_entry.grid(row=3, column=1, padx=10, pady=5)

    ttk.Label(email_frame, text="Message Content:").grid(row=4, column=0, sticky='ne', padx=10, pady=5)
    content_text = tk.Text(email_frame, width=50, height=10)
    content_text.grid(row=4, column=1, padx=10, pady=5)

    send_button = ttk.Button(email_frame, text="Send Email", command=emailsend)
    send_button.grid(row=5, column=1, pady=10)

    contact_frame = ttk.Frame(notebook)
    notebook.add(contact_frame, text='Contacts')


    form_frame = ttk.LabelFrame(contact_frame,
                                    text="Add / Update Contact")
    form_frame.pack(side='left', padx=10, pady=10,fill='y')

    ttk.Label(form_frame, text="Name:").pack(pady=5)
    name_entry = ttk.Entry(form_frame)
    name_entry.pack(pady=5)

    ttk.Label(form_frame, text="Phone:").pack(pady=5)
    phone_entry = ttk.Entry(form_frame)
    phone_entry.pack(pady=5)

    ttk.Label(form_frame, text="Email:").pack(pady=5)
    email_entry = ttk.Entry(form_frame)
    email_entry.pack(pady=5)

    ttk.Label(form_frame, text="Address:").pack(pady=5)
    address_entry = ttk.Entry(form_frame)
    address_entry.pack(pady=5)

    ttk.Label(form_frame, text="Birthday (yyyy-mm-dd):").pack(pady=5)
    birthday_entry = ttk.Entry(form_frame)
    birthday_entry.pack(pady=5)

    ttk.Label(form_frame, text="Category:").pack(pady=5)
    category_entry = ttk.Entry(form_frame)
    category_entry.pack(pady=5)


    ttk.Button(form_frame, text="Add Contact", command=add_contact).pack(pady=10)
    ttk.Button(form_frame, text="Update Contact by ID", command=prompt_update_by_id).pack(pady=10)
    ttk.Button(form_frame, text="Delete Selected", command=delete_contact).pack(pady=10)

    search_frame = ttk.Frame(contact_frame)
    search_frame.pack(side='top', padx=10, pady=10)

    ttk.Label(search_frame, text="Search by Name/Phone:").pack(side='left', padx=5)
    search_entry = ttk.Entry(search_frame)
    search_entry.pack(side='left', padx=5)

    search_button = ttk.Button(search_frame, text="Search", command=search_contacts)
    search_button.pack(side='left', padx=5)

    show_all_button = ttk.Button(search_frame, text="Show All Contacts", command=show_all_contacts)
    show_all_button.pack(side='left', padx=5)

    tree_frame = ttk.Frame(contact_frame)
    tree_frame.pack(side='right', fill='both', expand=True, padx=10,
                        pady=10)

    columns = ("ID", "Name", "Phone", "Email", "Address", "Birthday", "Category")
    tree = ttk.Treeview(tree_frame, columns=columns, show='headings')
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=140)
        tree.pack(fill='both', expand=True)

    refresh_tree()

    root.mainloop()

else:
    messagebox.showerror("Error", "AUTHENTICATION FAILED")
