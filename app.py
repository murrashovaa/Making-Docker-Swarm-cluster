from flask import Flask, render_template_string
import os

app = Flask(__name__)

# Получаем версию из переменной окружения или используем по умолчанию
VERSION = os.environ.get('APP_VERSION', '1.0')

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Docker Swarm</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        .container { text-align: center; }
        .name { font-size: 24px; color: #333; }
        .version { font-size: 18px; color: #666; margin-top: 10px; }
        .info { margin-top: 20px; font-size: 14px; color: #888; }
    </style>
</head>
<body>
    <div class="container">
        <div class="name">Мурашова В.А.</div>
        <div class="version">Версия приложения: {{ version }}</div>
        <div class="info">МИВТT 25-5</div>
        <div class="info">Хост: {{ hostname }}</div>
    </div>
</body>
</html>
"""

@app.route('/')
def hello():
    import socket
    hostname = socket.gethostname()
    return render_template_string(HTML_TEMPLATE, version=VERSION, hostname=hostname)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)