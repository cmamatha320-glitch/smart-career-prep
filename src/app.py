from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Smart Career Prep - Welcome Ammu!"

if __name__ == '__main__':
    app.run(debug=True)