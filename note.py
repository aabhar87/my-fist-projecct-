
# Import tkinter module and library
import tkinter as tk
from tkinter import filedialog, messagebox

# Main window
root = tk.Tk()
root.title("Lazy Panda")
root.geometry("800x600")

# Create text area
text = tk.Text(
    root,
    wrap=tk.WORD,
    font=("Playfair Display", 14)
)
text.pack(fill="both", expand=True)


# Function 1 - New file
def new_file():
    text.delete("1.0", tk.END)


# Function 2 - Open file
def open_file():
    file_path = filedialog.askopenfilename(
        filetypes=[
            ("Text files", "*.txt"),
            ("All files", "*.*")
        ]
    )

    if file_path:
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                text.delete("1.0", tk.END)
                text.insert(tk.END, file.read())

        except Exception as e:
            messagebox.showerror("Error", str(e))


# Function 3 - Save file
def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[
            ("Text files", "*.txt"),
            ("All files", "*.*")
        ]
    )

    if file_path:
        try:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(text.get("1.0", "end-1c"))

            messagebox.showinfo(
                "Success",
                "File saved successfully!"
            )

        except Exception as e:
            messagebox.showerror("Error", str(e))


# Menu bar
menu = tk.Menu(root)
root.config(menu=menu)

# File menu
file_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="File", menu=file_menu)

# Menu commands
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)

file_menu.add_separator()

file_menu.add_command(label="Exit", command=root.destroy)


# Start application
root.mainloop()
