import socket
import paramiko
import threading

# Load host key (make sure this file exists)
host_key = paramiko.RSAKey(filename="test_rsa.key")


class Server(paramiko.ServerInterface):
    def check_channel_request(self, kind, chanid):
        if kind == "session":
            return paramiko.OPEN_SUCCEEDED
        return paramiko.OPEN_FAILED_ADMINISTRATIVELY_PROHIBITED

    def check_auth_password(self, username, password):
        if username == "root" and password == "toor":
            return paramiko.AUTH_SUCCESSFUL
        return paramiko.AUTH_FAILED


def start_server():
    server_ip = "0.0.0.0"   # listen on all interfaces
    port = 2222

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind((server_ip, port))
    sock.listen(5)

    print(f"[+] Listening on {server_ip}:{port} ...")

    client, addr = sock.accept()
    print(f"[+] Connection from {addr}")

    transport = paramiko.Transport(client)
    transport.add_server_key(host_key)

    server = Server()
    transport.start_server(server=server)

    chan = transport.accept(20)
    if chan is None:
        print("[-] No channel")
        return

    print("[+] Authenticated!")

    # Receive initial message
    print("[Client]:", chan.recv(1024).decode())

    chan.send(b"Welcome to SSH server")

    try:
        while True:
            command = input("Enter command: ")

            if command == "exit":
                chan.send(b"exit")
                print("[*] Closing connection")
                break

            chan.send(command.encode())

            response = chan.recv(4096).decode()
            print(response)

    except KeyboardInterrupt:
        print("\n[*] Interrupted")

    chan.close()
    transport.close()


if __name__ == "__main__":
    start_server()