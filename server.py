import socket

def main():
    host = 'localhost'
    port = 8080

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((host, port))
        s.listen(5)
        print(f"✅ Сервер запущен! Откройте: http://{host}:{port}")
        
        while True:
            conn, addr = s.accept()
            with conn:
                data = conn.recv(1024)
                if not data:
                    continue

                # Получаем первую строку запроса
                request_line = data.decode('utf-8').split('\r\n')[0]
                parts = request_line.split()
                if len(parts) < 2:
                    continue
                path = parts[1]  # Например: '/', '/ne_sushestvuet'

                # Роутинг
                if path == '/':
                    body = '<h1>Hello, Web!</h1>'
                    response = (
                        'HTTP/1.1 200 OK\r\n'
                        'Content-Type: text/html; charset=utf-8\r\n'
                        f'Content-Length: {len(body)}\r\n'
                        '\r\n'
                        + body
                    )
                else:
                    # Любой другой путь → 404
                    body = '<h1>404 Not Found</h1><p>Страница не существует.</p>'
                    response = (
                        'HTTP/1.1 404 Not Found\r\n'
                        'Content-Type: text/html; charset=utf-8\r\n'
                        f'Content-Length: {len(body)}\r\n'
                        '\r\n'
                        + body
                    )

                conn.sendall(response.encode('utf-8'))

if __name__ == '__main__':
    main()