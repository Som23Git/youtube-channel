# Notes

- FastAPI, Flask or Django - Which Should You Use? - https://www.youtube.com/watch?v=cNlJCQHSmbE

In the YT video, the author explains about the basics, performance difference, learning curve, how easy to setup, which framework is better, production-ready or NOT between the FASTAPI, Flask, and Django.

- Comparison chart:

![comparison_chart_libraries_vs_frameworks](assets/comparison_chart_libraries_vs_frameworks.jpg)

Credits: https://talkdev.com/uploads/2025/05/1748431556252-Libraries%20vs%20Frameworks%20Know%20the%20Difference.jpg

----
my code:

#### Without Library or Framework (Pure Python)

We’re doing this in pure Python, meaning no external libraries or frameworks — only the Python standard library. We’ll use socket because it comes with Python.

Docs: 
Socket: https://docs.python.org/3/library/socket.html
Socket objects: https://docs.python.org/3/library/socket.html#socket-objects.

How to test what's inside the socket library:

```
python3
import socket
help(socket.socket)
```

Understanding all the methods and public APIs available for us:
```
python3
Python 3.13.7 (main, Aug 14 2025, 11:12:11) [Clang 17.0.0 (clang-1700.0.13.3)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> import socket
>>> dir(socket.socket)
['__class__', '__del__', '__delattr__', '__dir__', '__doc__', '__enter__', '__eq__', '__exit__', '__firstlineno__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__slots__', '__static_attributes__', '__str__', '__subclasshook__', '__weakref__', '_accept', '_check_sendfile_params', '_closed', '_decref_socketios', '_io_refs', '_real_close', '_sendfile_use_send', '_sendfile_use_sendfile', 'accept', 'bind', 'close', 'connect', 'connect_ex', 'detach', 'dup', 'family', 'fileno', 'get_inheritable', 'getblocking', 'getpeername', 'getsockname', 'getsockopt', 'gettimeout', 'listen', 'makefile', 'proto', 'recv', 'recv_into', 'recvfrom', 'recvfrom_into', 'recvmsg', 'recvmsg_into', 'send', 'sendall', 'sendfile', 'sendmsg', 'sendto', 'set_inheritable', 'setblocking', 'setsockopt', 'settimeout', 'shutdown', 'timeout', 'type']
>>> quit

```python
import socket

server = socket.socket()
server.bind(("localhost", 8080))
server.listen(1)

print("Waiting for connection...")

client_socket, client_addr = server.accept()

print("Client address:", client_addr)
print("Client socket:", client_socket)

request = client_socket.recv(1024)
print("Request received:")
print(request.decode())

client_socket.sendall(b"HTTP/1.1 200 OK\n\nHello!")

client_socket.close()
```

The server socket is like a receptionist. When a client arrives, the receptionist creates a private phone line (client_socket) and hands us the caller’s ID (client_addr).


![socket_client_server_flow.jpg](assets/socket_client_server_flow.jpg)

We can add the Figma make file too here - videos/2026-01-05-framework-vs-library/assets/server_client_interactions.make

Also, I have created a debugger so we can use two CLIs to check what's happening using the `curl localhost:8080`.



```
python3
Python 3.13.7 (main, Aug 14 2025, 11:12:11) [Clang 17.0.0 (clang-1700.0.13.3)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> import socket
>>> server = socket.socket()
>>> server.bind(("localhost", 8080))
>>> server.listen(1)
>>> print("Waiting for connection...")
Waiting for connection...
>>> client_socket, client_addr = server.accept()
print("Client address:", client_addr)
print("Client socket:", client_socket)
>>> print("Client address:", client_addr)
Client address: ('127.0.0.1', 49583)
>>> print("Client socket:", client_socket)
Client socket: <socket.socket fd=8, family=2, type=1, proto=0, laddr=('127.0.0.1', 8080), raddr=('127.0.0.1', 49583)>
>>> request = client_socket.recv(1024)
>>> print("Request received:")
Request received:
>>> print(request.decode())
GET / HTTP/1.1
Host: localhost:8080
Connection: keep-alive
sec-ch-ua: "Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"
sec-ch-ua-mobile: ?0
sec-ch-ua-platform: "macOS"
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Sec-Fetch-Site: none
Sec-Fetch-Mode: navigate
Sec-Fetch-User: ?1
Sec-Fetch-Dest: document
Accept-Encoding: gzip, deflate, br, zstd
Accept-Language: en-US,en;q=0.9
Cookie: ajs_anonymous_id=4fd73493-7fe4-4fd4-bc4c-f63447bea2f8; username-localhost-8888="2|1:0|10:1765130757|23:username-localhost-8888|192:eyJ1c2VybmFtZSI6ICI3ZTUyNWM5OTQyYzk0ZWQ0YmE5NzE4N2ExZmQ2YTY0NiIsICJuYW1lIjogIkFub255bW91cyBDYXJwbyIsICJkaXNwbGF5X25hbWUiOiAiQW5vbnltb3VzIENhcnBvIiwgImluaXRpYWxzIjogIkFDIiwgImNvbG9yIjogbnVsbH0=|555f1fb5400dd687ab8f04fa05
>>> client_socket.sendall(b"HTTP/1.1 200 OK\n\nHello!")
>>> client_socket.close()
```

- Using library:

```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello, World"

app.run()
```

- Using Framework:

```python
from django.http import HttpResponse

def hello(request):
    return HttpResponse("Hello, World")
```

----

basic table:

| Approach       | Control   | Speed     | Flexibility | Best For              |
| -------------- | --------- | --------- | ----------- | --------------------- |
| No abstraction | Very High | Very Slow | Very High   | Learning fundamentals |
| Library        | High      | Medium    | High        | Custom solutions      |
| Framework      | Medium    | Fast      | Medium      | Production apps       |

Created a figma design for ease of conversation.

