from flask import Flask

app=Flask(__name__)

@app.route('/')
def home():
    return "this is home page"

@app.route('/about')
def about():
    return "this is about"

@app.route('/contact')
def contact():
    return "this is contanct section"

if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000,debug=True)