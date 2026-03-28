import tkinter as tk
from tkinter import ttk
from tkinter.filedialog import *

window = tk.Tk()
window.geometry("400x400")
window.config(bg = "white")
window.title("Memorizer")

def add_entries():
    new_entry = add_entry.get()
    list_box.insert(tk.END, new_entry)
    add_entry.delete(0, tk.END)

def delete_entries():
    selected_indices = list_box.curselection()
    for i in selected_indices[::-1]:
        list_box.delete(i)

def save_entries():
    #getting save dialoge box
    file_out = asksaveasfile(defaultextension = ".txt")
    if file_out is not None:
        #getting all items from listbox and adding to file
        for i in list_box.get(0, tk.END):
            print(i.strip(), file = file_out)
        
        list_box.delete(0, tk.END)




open_button = tk.Button(window, text = "Open", bg = "white", fg = "black", bd = 3, relief = tk.GROOVE, font = ("Ariel", 18))
open_button.place(x = 50, y = 20)

save_button = tk.Button(window, text = "Save", bg = "white", fg = "black", bd = "3", relief = tk.GROOVE, font = ("Ariel", 18), command = save_entries)
save_button.place(x = 150, y = 20)

delete_button = tk.Button(window, text = "Delete", bg = "white", fg = "black", bd =  3, relief = tk.GROOVE, font = ("Ariel", 18), command = delete_entries)
delete_button.place(x = 250, y = 20)

add_entry = tk.Entry(window, bg = "white", fg = "black", bd = 2, font = ("Ariel", 18))
add_entry.place(x = 25, y = 80)

add_button = tk.Button(window, text = "Add", bg = "white", fg = "black", bd = 3, relief = tk.GROOVE, font = ("Ariel", 18), command = add_entries)
add_button.place(x = 275, y = 80)

list_box = tk.Listbox(window, bg = "white", fg = "black", bd = 3, relief = tk.GROOVE, font = ("Ariel", 18), width = 29, selectmode= tk.MULTIPLE)
list_box.place(x = 25, y = 150)






window.mainloop()