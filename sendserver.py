import sys
import socket
import pickle

import rsa
import elg
from bcrypt import User


RSA = {
    "usr": lambda: User(rsa.RSASystem),
    "mes": "RSA"
}
ELG = {
    "usr": lambda: User(elg.ElgSystem),
    "mes": "ELG"
}
SYSTEMS = {
    "RSA": RSA,
    "Elgamal": ELG
}


class App:

    def __init__(self, system="RSA", port=12345):
        self.user = SYSTEMS[system]["usr"]()
        self.mes = SYSTEMS[system]["mes"]
        self.port = port


    def connected_menu(self, key=None):
        if key:
            self.user.change(o_kwargs=key)
        option = input("1 = send, 2 = receive: ")
        if option == "1":
            self.send()
        elif option == "2":
            self.receive()
        else:
            print("Invalid input")



class Server(App):

    def __init__(self, system="RSA", port=12345):
        super().__init__(system=system, port=port)

        self.init_server()


    def init_server(self):
        self.serv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.serv.bind(('0.0.0.0', self.port))
        self.serv.listen(5)


    def wait_connection(self):
        while True:
            self.conn, _ = self.serv.accept()
            while True:
                data = self.conn.recv(4096)
                if not data:
                    break

                from_client = pickle.loads(data)
                send_data = pickle.dumps([self.mes, self.user.return_self()])
                self.conn.send(send_data)

                if from_client[0] == self.mes:
                    self.connected_menu(from_client[1])

        self.conn.close()


    def send(self):
        mes = input("Input the message: ")
        mes = self.user.send(mes)
        send_data = pickle.dumps(mes)
        self.conn.send(send_data)
        self.connected_menu()


    def receive(self):
        while True:
            data = self.conn.recv(4096)
            if data:
                data = pickle.loads(data)
                ret = self.user.recive(*data)
                print(ret)
                break
        self.connected_menu()


    def close(self):
        self.conn.close()
        self.serv.close()
        print("closed")



class Client(App):

    def __init__(self, system="RSA", ip="0.0.0.0", port=12345):
        super().__init__(system=system, port=port)

        self.ip = ip
        self.init_connection()


    def init_connection(self):
        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.client.connect((self.ip, self.port))
        send_data = pickle.dumps([self.mes, self.user.return_self()])
        self.client.send(send_data)
        rec_data = self.client.recv(4096)
        from_server = pickle.loads(rec_data)
        if from_server[0] == self.mes:
            self.connected_menu(from_server[1])


    def send(self):
        mes = input("Input the message: ")
        mes = self.user.send(mes)
        send_data = pickle.dumps(mes)
        self.client.send(send_data)
        self.connected_menu()


    def receive(self):
        data = self.client.recv(4096)
        data = pickle.loads(data)
        ret = self.user.recive(*data)
        print(ret)
        self.connected_menu()



if __name__ == "__main__":
    if sys.argv[1] == "S":
        server = Server(system="Elgamal", port=8080)
        server.wait_connection()
    elif sys.argv[1] == "C":
        client = Client(system="Elgamal", port=8080)
