from flask import Flask

app = Flask()
@app.route('/')

def new_function():
    return "Hello, Verdant!"

app.run()