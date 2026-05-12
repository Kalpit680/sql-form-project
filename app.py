from flask import Flask, render_template, request
import sqlite3
import smtplib
from email.mime.text import MIMEText

app = Flask(__name__)

conn = sqlite3.connect('database.db')

conn.execute('''
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    phone TEXT,
    message TEXT
)
''')

conn.close()


# HOME PAGE
@app.route('/')
def home():
    return render_template('index.html')


# FORM SUBMISSION
@app.route('/submit', methods=['POST'])
def submit():

    # GET FORM DATA
    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']
    message = request.form['message']

    # STORE DATA IN SQL DATABASE
    conn = sqlite3.connect('database.db')

    conn.execute(
        'INSERT INTO users(name, email, phone, message) VALUES (?, ?, ?, ?)',
        (name, email, phone, message)
    )

    conn.commit()
    conn.close()

    # EMAIL CONFIGURATION
    sender_email = "business.kalpit@gmail.com"
    sender_password = "zdth jxqb oupl axgy"

    # EMAIL BODY
    email_body = f"""
Hello {name},

Thank you for filling out the form.

Here is a copy of your submitted response:

Name: {name}
Email: {email}
Phone: {phone}
Message: {message}

Your response has been stored successfully in our SQL database.

Regards,
Kalpit SQL Form Project
"""

    # CREATE EMAIL
    msg = MIMEText(email_body)

    msg['Subject'] = 'Copy of Your Form Submission'
    msg['From'] = sender_email
    msg['To'] = email

    try:
        # CONNECT TO GMAIL SMTP SERVER
        server = smtplib.SMTP('smtp.gmail.com', 587)

        server.starttls()

        # LOGIN
        server.login(sender_email, sender_password)

        # SEND EMAIL
        server.send_message(msg)

        # CLOSE SERVER
        server.quit()

        return f"""
        <h2>Form Submitted Successfully!</h2>
        <p>Thank you, {name}.</p>
        <p>Your response has been stored in the SQL database.</p>
        <p>A copy has also been sent to your email.</p>
        """

    except Exception as e:
        return f"""
        <h2>Form Saved But Email Failed</h2>
        <p>Data was stored successfully in SQL database.</p>
        <p>Email Error:</p>
        <pre>{e}</pre>
        """


if __name__ == '__main__':
    app.run(debug=True)