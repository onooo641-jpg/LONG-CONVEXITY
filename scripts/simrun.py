"""runs a test inside the prepared simulator process (scripts/simready.py): SOCKET=path python3 -I scripts/simrun.py scripts.MODULE args"""
import json
import os
import socket
import sys

c = socket.socket(socket.AF_UNIX)
c.connect(os.environ["SOCKET"])
c.sendall(json.dumps(sys.argv[1:]).encode())
while b := c.recv(65536):
    sys.stdout.buffer.write(b)
    sys.stdout.flush()
