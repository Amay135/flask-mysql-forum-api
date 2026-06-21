from flask import Flask, request, jsonify
from flask_mysqldb import MySQL
from config import DB_CONFIG

app = Flask(__name__)

# Konfigurasi database
app.config['MYSQL_HOST'] = DB_CONFIG["host"]
app.config['MYSQL_USER'] = DB_CONFIG["user"]
app.config['MYSQL_PASSWORD'] = DB_CONFIG["password"]
app.config['MYSQL_DB'] = DB_CONFIG["database"]

# Inisialisasi MySQL
mysql = MySQL(app)

# Tes koneksi MySQL
@app.route('/')
def index():
    try:
        cur = mysql.connection.cursor()
        cur.execute("SHOW TABLES;")
        tables = cur.fetchall()
        return jsonify({'tables': [table[0] for table in tables]})
    except Exception as e:
        return jsonify({'error': str(e)})

# Create User
@app.route('/create-user', methods=['POST'])
def create_user():
    data = request.json
    username = data["username"]
    email = data["email"]
    password_hash = data["password"]

    try:
        cur = mysql.connection.cursor()
        cur.execute(
            "INSERT INTO users (username, email, password_hash) VALUES (%s, %s, %s)",
            (username, email, password_hash),
        )
        mysql.connection.commit()
        return jsonify({'message': 'User created successfully!'})
    except Exception as e:
        return jsonify({'error': str(e)})

# Get All Users
@app.route('/users', methods=['GET'])
def get_users():
    try:
        cur = mysql.connection.cursor()
        cur.execute("SELECT id, username, email, created_at FROM users;")
        users = cur.fetchall()
        return jsonify({'users': users})
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True)
