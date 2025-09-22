from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello_world():
    # Return a simple string
    return 'Hello, World!'

@app.route('/<string:file>.py')
def load_code(file):
    print(file)
    root = os.path.dirname(__file__)
    fp = os.path.join(root, 'sources', f'{file}.py')
    try:
        t = open(fp, 'r').read()
    except FileNotFoundError:
        return 'import sys; print("Not Found"); sys.exit(1)', 404, {'Content-Type': 'text/plain'}
    return t, 200, {'Content-Type': 'text/python'}


# The following is a common practice to make the script runnable
if __name__ == '__main__':
    # Run the app in debug mode
    app.run(debug=True)