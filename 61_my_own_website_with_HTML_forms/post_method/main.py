from flask import Flask,render_template,request

app = Flask(__name__)


@app.route('/login', methods=['POST','GET'])
def login():
    return render_template("login.html")

@app.route('/login_user', methods=['POST','GET'])
def login_user():
    return render_template("index.html",name=request.form["fname"],surname=request.form["lname"])



if __name__ == "__main__":
    app.run(debug=True)
