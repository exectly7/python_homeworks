from flask import Flask, Response
from flask import jsonify
from flask import request
from dotenv import dotenv_values
from controller import calc_sum

app = Flask(__name__)

@app.route('/')
def server_info() -> str:
    return "My server"

@app.route('/author')
def author() -> Response:
    author_data = {
        "name": "Ivan",
        "course": 2,
        "age": 19
    }
    return jsonify(author_data)

@app.route('/sum')
def get_sum() -> Response:
    a = request.args.get('a', type=int)
    b = request.args.get('b', type=int)
    return jsonify({'sum': calc_sum(a, b)})

def get_port() -> int:
    config = dotenv_values(".env")
    if "PORT" in config:
        return int(config["PORT"])
    return 5000

def is_debug() -> bool:
    config = dotenv_values(".env")
    if "DEBUG" in config:
        return config["DEBUG"] == "True"
    return False

if __name__ == '__main__':
    app.run(debug=is_debug(), port=get_port())