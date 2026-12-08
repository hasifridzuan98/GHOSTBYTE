"""Local desktop dashboard. No network listener or password collection."""
import json
import tkinter as tk
from tkinter import ttk
from .engine import Engine

def main():
    engine = Engine()
    root = tk.Tk()
    root.title("GHOSTBYTE — Beyond the Visible")
    root.geometry("760x500")
    root.configure(bg="#080c12")
    tk.Label(root,text="GHOSTBYTE",font=("Monospace",24,"bold"),fg="#00ffb3",bg="#080c12").pack(pady=16)
    names = [n for n in engine.names() if n not in {"ghostpass"}]
    selected = tk.StringVar(value="ghostaudit")
    ttk.Combobox(root,textvariable=selected,values=names,state="readonly").pack(fill="x",padx=20)
    entry = ttk.Entry(root)
    entry.pack(fill="x",padx=20,pady=8)
    output = tk.Text(root,bg="#131c24",fg="#00ffb3",wrap="word")
    def run():
        output.delete("1.0","end")
        try:
            name=selected.get()
            if name not in names: raise ValueError("Invalid module")
            output.insert("end",json.dumps(engine.execute(name,entry.get()),indent=2))
        except (ValueError,OSError) as exc:
            output.insert("end",f"Error: {type(exc).__name__}")
    ttk.Button(root,text="Run local assessment",command=run).pack(pady=8)
    output.pack(fill="both",expand=True,padx=20,pady=12)
    root.mainloop()

if __name__ == "__main__":
    main()
