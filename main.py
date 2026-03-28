import tkinter as tk
from scanner import scan_target

def run_scan():
    target = entry_target.get()
    ports = entry_ports.get()
    scan_type = scan_option.get()

    if target == "" or ports == "":
        text_output.delete(1.0, tk.END)
        text_output.insert(tk.END, "Enter target and ports.\n")
        return

    if "-" not in ports:
        text_output.delete(1.0, tk.END)
        text_output.insert(tk.END, "Invalid port format. Use format like 1-100\n")
        return

    text_output.delete(1.0, tk.END)
    text_output.insert(tk.END, "Scanning... Please wait...\n")
    root.update()

    try:
        result = scan_target(target, ports, scan_type)
    except Exception as e:
        result = str(e)

    text_output.delete(1.0, tk.END)
    text_output.insert(tk.END, result)


def save_result():
    data = text_output.get(1.0, tk.END)
    with open("scan_result.txt", "w") as f:
        f.write(data)


# GUI Setup
root = tk.Tk()
root.title("Nmap Port Scanner")
root.geometry("650x600")
root.configure(bg="black")

# Title
tk.Label(root, text="Nmap Port Scanner", fg="lime", bg="black", font=("Arial", 18, "bold")).pack(pady=10)

# Target
tk.Label(root, text="Target (IP/Domain)", fg="cyan", bg="black").pack()
entry_target = tk.Entry(root, width=50, bg="black", fg="lime", insertbackground="white")
entry_target.pack()

# Ports
tk.Label(root, text="Ports (e.g. 1-1000)", fg="cyan", bg="black").pack()
entry_ports = tk.Entry(root, width=50, bg="black", fg="lime", insertbackground="white")
entry_ports.pack()

# Scan Type
scan_option = tk.StringVar()
scan_option.set("TCP")

tk.Label(root, text="Scan Type", fg="cyan", bg="black").pack()
tk.OptionMenu(root, scan_option, "TCP", "SYN", "Version").pack()

# Buttons
tk.Button(root, text="Start Scan", command=run_scan, bg="lime", fg="black").pack(pady=10)
tk.Button(root, text="Save Report", command=save_result, bg="orange", fg="black").pack()

# Output Frame
frame = tk.Frame(root, bg="black")
frame.pack(pady=10)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

text_output = tk.Text(
    frame,
    height=22,
    width=75,
    bg="black",
    fg="lime",
    insertbackground="white",
    yscrollcommand=scrollbar.set
)
text_output.pack(side=tk.LEFT)

scrollbar.config(command=text_output.yview)

root.mainloop()