
import tkinter as tk
from tkinter import ttk, messagebox
import requests

URL = "http://universities.hipolabs.com/search"

params = {
    "country": "IRAN"
}

try:
    response = requests.get(URL, params=params, timeout=20)
    response.raise_for_status()
    universities = response.json()

except requests.exceptions.RequestException as e:
    universities = []
    print("Connection Error:", e)

states = {}

for university in universities:
    state = university.get("state-province") or "نامشخص"

    if state not in states:
        states[state] = []

    states[state].append(university)

root = tk.Tk()
root.title("Iran Universities")
root.geometry("650x450")

frame1 = tk.Frame(root)
frame1.pack(fill="both", expand=True, padx=20, pady=20)

title = tk.Label(
    frame1,
    text="Select a Province",
    font=("Arial", 16)
)
title.pack(pady=10)

state_list = tk.Listbox(
    frame1,
    height=12,
    width=50,
    font=("Arial", 11)
)
state_list.pack(pady=10)

for state in sorted(states.keys()):
    state_list.insert(tk.END, state)

frame2 = tk.Frame(root)

title2 = tk.Label(
    frame2,
    text="Universities",
    font=("Arial", 16)
)
title2.pack(pady=10)

columns = ("name", "web_pages")

tree = ttk.Treeview(
    frame2,
    columns=columns,
    show="headings"
)

tree.heading("name", text="University Name")
tree.heading("web_pages", text="Website")

tree.column("name", width=260)
tree.column("web_pages", width=300)

tree.pack(
    fill="both",
    expand=True,
    pady=10
)

scrollbar = ttk.Scrollbar(
    frame2,
    orient="vertical",
    command=tree.yview
)

tree.configure(yscrollcommand=scrollbar.set)
scrollbar.place(relx=0.99, rely=0.15, relheight=0.75)

def show_universities():

    selection = state_list.curselection()

    if not selection:
        messagebox.showwarning(
            "Warning",
            "Please select a province!"
        )
        return

    selected_state = state_list.get(selection[0])

    for item in tree.get_children():
        tree.delete(item)

    for university in states[selected_state]:

        name = university.get("name", "Unknown")

        websites = university.get("web_pages", [])

        website = ", ".join(websites) if websites else "No website"

        tree.insert(
            "",
            tk.END,
            values=(name, website)
        )

    frame1.pack_forget()
    frame2.pack(fill="both", expand=True, padx=20, pady=20)


def return_to_first_form():

    frame2.pack_forget()
    frame1.pack(fill="both", expand=True, padx=20, pady=20)

show_button = tk.Button(
    frame1,
    text="Show",
    command=show_universities,
    width=15
)
show_button.pack(pady=10)

return_button = tk.Button(
    frame2,
    text="Return",
    command=return_to_first_form,
    width=15
)
return_button.pack(pady=10)

if not universities:
    messagebox.showerror(
        "Error",
        "Could not retrieve university information!"
    )

root.mainloop()
