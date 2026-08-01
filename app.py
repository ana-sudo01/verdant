from flask import Flask, render_template 

app = Flask(__name__)
@app.route('/')

def new_function():
    return render_template("index.html")

app.run()