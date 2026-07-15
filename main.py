import tkinter as tk

from tkinter import filedialog, messagebox

from telegram_bot import send_messages

import threading



contacts_file = ""
message_file = ""



def choose_contacts():

    global contacts_file

    contacts_file = filedialog.askopenfilename(
        filetypes=[
            ("Excel files","*.xlsx")
        ]
    )

    contacts_label.config(
        text=contacts_file
    )



def choose_message():

    global message_file

    message_file = filedialog.askopenfilename(
        filetypes=[
            ("Excel files","*.xlsx")
        ]
    )

    message_label.config(
        text=message_file
    )



def start():


    if not contacts_file or not message_file:

        messagebox.showerror(
            "Error",
            "Select both files"
        )

        return



    thread = threading.Thread(
        target=send_messages,
        args=(
            contacts_file,
            message_file
        )
    )


    thread.start()




window = tk.Tk()

window.title(
    "Telegram Message Sender"
)

window.geometry(
    "600x400"
)
window.config(bg='#3d04cf')



tk.Button(
    window,
    text="Select Message Excel",
    command=choose_message,
    bg="pink"
).pack(
    pady=20
)



message_label=tk.Label(
    window,
    text="No file selected"
)

message_label.pack()



tk.Button(
    window,
    text="Select Contacts Excel",
    command=choose_contacts,
    bg='pink'
).pack(
    pady=20
)



contacts_label=tk.Label(
    window,
    text="No file selected"
)

contacts_label.pack()



tk.Button(
    window,
    text="START",
    command=start,
    width=20,
    height=2
).pack(
    pady=40
)



window.mainloop()