import tkinter as tk

root = tk.Tk()

root.minsize(500,400)
root.overrideredirect(True)

root.attributes("-alpha", 0.5)
photo = tk.PhotoImage(file="cyclops.gif")

remove_button = tk.Button(root, text="X", command=root.destroy)
remove_button.pack(side="top", anchor="ne")

tk.Label(root, image=photo).pack()
root.mainloop()