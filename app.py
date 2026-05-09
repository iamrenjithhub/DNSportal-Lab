from flask import Flask, render_template, request
import pymysql

from dns_update import add_dns, delete_dns

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/submit', methods=['POST'])
def submit():

    hostname = request.form['hostname']
    ip = request.form['ip']
    request_type = request.form['request_type']

    status = "FAILED"

    try:

        if request_type == 'add':
            add_dns(hostname, ip)
            status = 'ADDED'

        elif request_type == 'delete':
            delete_dns(hostname)
            status = 'DELETED'

        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='Root@123',
            database='dnsportal'
        )

        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO dns_requests
            (hostname, ip_address, request_type, status)
            VALUES (%s,%s,%s,%s)
            """,
            (hostname, ip, request_type, status)
        )

        connection.commit()

        cursor.close()

        connection.close()

    except Exception as e:
        print("ERROR:", e)

    return render_template('success.html')


@app.route('/logs')
def logs():

    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='Root@123',
        database='dnsportal'
    )

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM dns_requests")

    data = cursor.fetchall()

    cursor.close()

    connection.close()

    return render_template('logs.html', logs=data)


if __name__ == '__main__':
    app.run(debug=True)
