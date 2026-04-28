import paramiko
# make connection to ssh server and run one command 
def ssh_command(ip='192.168.1.1',port=2222,user=None,passwd=None,command='id'):
    client = paramiko.SSHClient()
    # This is to automatically add the hostname and new host key to the local HostKeys object, and save it.
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy()) #explain this in details
    client.connect(ip,port=port,username=user,password=passwd)
    _, stdout, stderr = client.exec_command(command)
    output = stdout.read() + stderr.read()
    if output:
        print('---------OUTPUT---------')
        for line in output.decode().splitlines():
            print(line)
    # ssh_session = client.get_transport().open_session()
    # if ssh_session.active:
    #     ssh_session.exec_command(command)
    #     print(ssh_session.recv(1024))
if __name__ == '__main__':
    import getpass
    user = input("Enter SSH username: ")
    passwd = getpass.getpass("Enter SSH password: ")
    ip = input("Enter target IP: ")
    port = int(input("Enter SSH port (default 22): ") or 22)
    command = input("Enter command to execute: ")
    ssh_command(ip, port, user, passwd, command)