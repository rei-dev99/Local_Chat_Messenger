import socket
import os

def main():
    sock = socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM)
    server_address = '/tmp/udp_socket_file'
    address = '/tmp/udp_client_socket_file'

    try:
        os.unlink(address)
    except FileNotFoundError:
        pass
    
    print('使えるコマンド: name, address, email, text')
    fake_text = input('どんな情報を生成したいですか？')
    message = fake_text

    sock.bind(address)

    try:
        print('sending {!r}'.format(message))
        sent = sock.sendto(message.encode('utf-8'), server_address)

        print('waiting to receive')
        
        data, server = sock.recvfrom(4096)
        data = data.decode('utf-8')
        print('received {!r}'.format(data))

    finally:
        print('closing socket')
        sock.close()
    
main()