
from flask import Flask, render_template_string
import datetime
from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def index():
    current_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Привет! Это мой Flask-проект</title>
    </head>
    <body>
        <h1>Привет! Это мой Flask-проект</h1>
        <p>Текущее время сервера: {current_time}</p>
    </body>
    </html>
    """
    return html

    return render_template('index.html', current_time=datetime.now())


if __name__ == '__main__':
    app.run(debug=True)
