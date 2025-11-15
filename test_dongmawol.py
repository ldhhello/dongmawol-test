import struct
import unittest
import socket
import packet

class TestClient(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sock = socket.create_connection(("127.0.0.1", 6002))

    @classmethod
    def tearDownClass(cls):
        cls.sock.close()

    def test_handshake(self):
        res = self.sock.recv(4096)
        print(res)
        self.assertEqual(res, packet.to_packet(1, [b'Mafia_Server 2.0_Beta'])) # METHOD_HELLO
        self.sock.send(packet.to_packet(100, ["동현".encode()])) # METHOD_NICKNAME

    def test_room_list(self):
        self.sock.send(packet.to_packet(10000, [])) # METHOD_ROOM_LIST
        res = self.sock.recv(4096)
        print(res)
        self.assertEqual(res, packet.to_packet(10000, [])) # 생성된 방이 없기 때문에 빈 배열 반환

    def test_invalid_room_size(self):
        self.sock.send(packet.to_packet(10001, [
            "테스트 방".encode(), 
            struct.pack('>I', 100), 
            struct.pack('>I', 0), 
            b''])) # METHOD_CREATE_ROOM
        # 2번째 인자는 게임 최대 인원수로, 4 이하 12 이상이면 방 생성에 실패함

        res = self.sock.recv(4096)
        print(res)
        self.assertEqual(res, packet.to_packet(2147483647, [b'\0\0\0\0'])) # METHOD_ERROR, STRING_ROOM_SIZE_IS_INVALID

    def test_invalid_room_size_2(self):
        self.sock.send(packet.to_packet(10001, [
            "테스트 방".encode(), 
            struct.pack('>I', 2), 
            struct.pack('>I', 0), 
            b''])) # METHOD_CREATE_ROOM
        # 2번째 인자는 게임 최대 인원수로, 4 이하 12 이상이면 방 생성에 실패함

        res = self.sock.recv(4096)
        print(res)
        self.assertEqual(res, packet.to_packet(2147483647, [b'\0\0\0\0'])) # METHOD_ERROR, STRING_ROOM_SIZE_IS_INVALID

    def test_join_invalid_room(self):
        self.sock.send(packet.to_packet(10002, [struct.pack('>I', 100)])) # METHOD_JOIN_ROOM
        # 100번 방에 참가 시도

        res = self.sock.recv(4096)
        print(res)
        self.assertEqual(res, packet.to_packet(2147483647, [b'\0\0\0\4'])) # METHOD_ERROR, STRING_ROOM_DOES_NOT_EXIST