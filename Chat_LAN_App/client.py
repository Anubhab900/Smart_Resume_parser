import socket
import threading
import logging
import tkinter as tk
from tkinter import scrolledtext, messagebox, simpledialog

# =====================
# Logging Setup
# =====================

logger = logging.getLogger("SocketClient")
logger.setLevel(logging.DEBUG)

client_handler = logging.FileHandler("client.log")
client_handler.setLevel(logging.DEBUG)

formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
client_handler.setFormatter(formatter)
logger.addHandler(client_handler)

# Function to log messages with different levels
def log_message(message,lvl="DEBUG"):
    if lvl == "DEBUG":
        logger.debug(message)
    elif lvl == "INFO":
        logger.info(message)
    elif lvl == "WARNING":
        logger.warning(message)
    elif lvl == "ERROR":
        logger.error(message)

# =====================
# Connection Setup
# =====================

SERVER = "127.0.0.1"   
PORT = 5000


class ChatClient:
    def __init__(self,root):
        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.client.connect((SERVER, PORT))
        log_message(f"Connected to server at {SERVER}:{PORT}","INFO")
        
        
        self.root = root
        self.root.title("Chat App")
        self.root.resizable(True, True)
        self.root.configure(bg="#822c2c")
        self.root.image = tk.PhotoImage(file="chat.png")
        self.root.tk.call('wm', 'iconphoto', self.root._w, self.root.image)
        self.root.geometry("400x500")
    
        self.username = simpledialog.askstring("Username", "Enter your name:", parent=root)
        self.label = tk.Label(root, text=f"Welcome to the Chat! {self.username}", bg="#822c2c", fg="white", font=("Arial", 16))
        self.label.pack(pady=20)

        self.chat_area = scrolledtext.ScrolledText(root, state='disabled')
        self.chat_area.configure(bg="#f0f0f0", fg="#333333", font=("Arial", 12))    
        self.chat_area.config(state='disabled',borderwidth=2, relief="groove")
        self.chat_area.pack(padx=10, pady=10)
        
        
        self.msg_entry = tk.Entry(root, width=50)
        self.msg_entry.pack(padx=30, pady=10)
        self.msg_entry.bind("<Return>", self.send_message)
        self.send_button = tk.Button(root, text="Send", command=self.send_message)
        self.send_button.pack(padx=10, pady=10)
        
        self.client.send(self.username.encode("utf-8"))
        self.receive_thread = threading.Thread(target=self.receive_messages, daemon=True)
        self.receive_thread.start()
    
    # Mute the client by disabling the message entry and send button
    def mute_client(self):
        self.msg_entry.config(state='disabled')
        self.send_button.config(state='disabled')
        log_message(f"{self.username} has been muted.","INFO")
        messagebox.showinfo("Muted", "You are muted. You can still receive messages but cannot send.")


    def unmute_client(self):
        self.msg_entry.config(state='normal')
        self.send_button.config(state='normal')
        log_message(f"{self.username} has been unmuted.","INFO")
        messagebox.showinfo("Unmuted", "You are unmuted. You can now send messages.")




    def receive_messages(self):
        while True:
            try:
                message = self.client.recv(1024).decode("utf-8")
                if not message:
                    break
                self.chat_area.config(state='normal')
                self.chat_area.insert(tk.END, message + "\n")
                self.chat_area.yview(tk.END)
                self.chat_area.config(state='disabled')
                log_message(f"Received: {message}","INFO")
            except Exception as e:
                log_message(f"Receive error: {e}","ERROR")
                break

    def send_message(self, event=None):
        msg = self.msg_entry.get()      

        if msg:
            try:
                self.client.send(msg.encode("utf-8"))
                self.display_message(f"You: {msg}")
                log_message(f"Sent: {msg}","INFO")
                self.msg_entry.delete(0, tk.END)
            except Exception as e:
                log_message(f"Send error: {e}","ERROR")
                messagebox.showerror("Error", "Failed to send message.")
                self.client.close()
                self.root.quit()

        if msg == "/exit":
            self.client.send(msg.encode("utf-8"))
            self.client.close()
            self.root.quit()

        if msg == "/clear":
            self.chat_area.config(state='normal')
            self.chat_area.delete(1.0, tk.END)
            self.chat_area.config(state='disabled')
            log_message("Chat cleared.","INFO")

        
        mute_button = tk.Button(self.root, text="Mute", command=lambda: self.mute_client())
        mute_button.pack()
            
        # button to unmute
        unmute_button = tk.Button(self.root, text="Unmute", command=lambda: self.unmute_client())
        unmute_button.pack()


            

    # Display message in the chat area        
    def display_message(self, msg):
        self.chat_area.config(state='normal')
        self.chat_area.insert(tk.END, msg + "\n")
        self.chat_area.config(state='disabled')
        self.chat_area.yview(tk.END)        
        
if __name__ == "__main__":
    root = tk.Tk()
    client = ChatClient(root)
    root.mainloop()




