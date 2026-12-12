from flask import Flask,request

app = Flask(__name__)
@app.route('/')
def home():
    return 'Hello World!'

@app.route("/about")
def about():
    return 'About page'

@app.route('/submit',methods = ['POST','GET'])
def submit():
    if request.method == 'POST':
        return 'you sent the data'
    else:
        return 'you are only viewing the form'
