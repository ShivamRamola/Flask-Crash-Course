from flask import Flask, request, make_response

app = Flask(__name__)

@app.route('/')

def home():
    return "<h1>Hello, World!</h1>"


@app.route('/hii', methods=['GET', 'POST'])

def hii():
    response = make_response()
    response.status_code = 202
    response.headers['content-type'] = 'text/plain'
    return response

@app.route('/hello', methods=['GET', 'POST'])

def hello():
    if request.method == 'POST':
        return "Hello from a POST request!\n"
    elif request.method == 'GET':
        return "Hello from a GET request!\n"
    else:
        return "Unsupported HTTP method!\n"

@app.route('/greet/<name>')
def greet(name):
    return F"Hello, {name}!"

@app.route('/add/<int:num1>/<int:num2>')
def add(num1, num2):
    return f"{num1} + {num2} = {num1 + num2}"


@app.route('/handle_url_params')
def handle_params():
    if 'greeting' in request.args.keys() and 'name' in request.args.keys():
        greeting = request.args['greeting']
        name = request.args.get('name')
        return f"{greeting}, {name}!"
    else:
        return 'Some paramenters are missing!'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5555, debug=True )  
