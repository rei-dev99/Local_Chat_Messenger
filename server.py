import socket
import os
from faker import Faker

def main():
    
    sock = socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM)

    server_address = '/tmp/udp_socket_file'

    try:
        os.unlink(server_address)
    except FileNotFoundError:
        pass

    print('starting up on {}'.format(server_address))

    sock.bind(server_address)

    while True:
        print('\nwaiting to receive message')

        data, address = sock.recvfrom(4096)
        data = data.decode('utf-8')

        print('received {} bytes from {}'.format(len(data), address))
        print(data)

        if data:
            new_data = fake_data(data)
            sent = sock.sendto(new_data.encode('utf-8'), address)
            print('sent {} bytes back to {}'.format(sent, address))


def fake_data(data):
    fake = Faker('ja_JP')

    if data == 'name':
        return fake.name()
    elif data == 'address':
        return fake.address()
    elif data == 'email':
        return fake.email()
    elif data == 'text':
        return fake.text()
    else:
        return 'コマンドが見つかりません。'

main()