from flask import Flask
import pymysql

app=Flask(__name__)


@app.route('/')
def home():
    return "hello,flask"

@app.route('/insert')
def insert_data():
    connection=pymysql.connect(
        host='sql_container',
        user='root',
        password='rootpassword',
        database='mydatabase'
    )
    cursor=connection.cursor()
    insert_query="Insert into users (name,email) VALUES (%s,%s)"
    data=('lakshay','lakshay@gmail.com')

    cursor.execute(insert_query,data)
    connection.commit()
    cursor.close()
    connection.close()
    return "Data inserted successfully"


if __name__=="__main__":
    app.run(host='0.0.0.0',port=5000,debug=True)

