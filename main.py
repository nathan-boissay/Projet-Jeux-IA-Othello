import tkinter as tk
from gui import OthelloGUI

def main():
    root = tk.Tk()
    app = OthelloGUI(root)
    
    # Run the Tkinter event loop
    root.mainloop()

if __name__ == "__main__":
    main()
