import socket
import threading
import logging

PORT = 5000
SERVER = "0.0.0.0"  
clients = {}

# Logging
logger = logging.getLogger("SocketServer")
logger.setLevel(logging.DEBUG)

server_handler = logging.FileHandler("server.log")
server_handler.setLevel(logging.DEBUG)
formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
server_handler.setFormatter(formatter)
logger.addHandler(server_handler)

def log_message(message,lvl):
    if lvl == "DEBUG":
        logger.debug(message)
    elif lvl == "INFO":
        logger.info(message)
    elif lvl == "WARNING":
        logger.warning(message)
    elif lvl == "ERROR":
        logger.error(message)

def broadcast_message(message, sender_conn):
    #print(clients)
    for conn in list(clients.keys()):   
        if conn != sender_conn:
            try:
                conn.send(message.encode("utf-8"))
            except:
                conn.close()
                del clients[conn]

def handle_client(conn, addr):
    try:
        name = conn.recv(1024).decode("utf-8")
        clients[conn] = name

        log_message(f"{name} ({addr}) connected.","INFO")
        broadcast_message(f"{name} has joined the chat!", conn)

        while True:
            message = conn.recv(1024).decode("utf-8")

            if not message:  
                break

            if message == "/exit":  
                break

            broadcast_message(f"{name}: {message}", conn)

    except Exception as e:
        log_message(f"Error: {e}","ERROR")

    finally:
        if conn in clients:
            log_message(f"{clients[conn]} disconnected.")
            broadcast_message(f"{clients[conn]} has left the chat.", conn)
            del clients[conn]

        conn.close()

def start():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((SERVER, PORT))
    server.listen()

    log_message(f"Server running on {SERVER}:{PORT}","INFO")
    log_message(f"Server listening on {SERVER}:{PORT}","INFO")

    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

start()