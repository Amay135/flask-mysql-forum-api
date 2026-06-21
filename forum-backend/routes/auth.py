from flask import Blueprint, request, jsonify
from utils.helpers import hash_password, check_password
from models.user import create_user, get_user_by_email
from flask_mysql import MySQL

auth_routes = Blueprint("auth_routes", __name__)

@auth_routes.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data['username']
    email = data['email']
    password = hash_password(data['password'])

    conn = MySQL().connect()
    create_user(conn, username, email, password)

    return jsonify({"message": "User registered successfully"}), 201

@auth_routes.route('/login', methods=['POST'])
def login():
    data = request.json
    email = data['email']
    password = data['password']

    conn = MySQL().connect()
    user = get_user_by_email(conn, email)

    if user and check_password(password, user[3]):
        return jsonify({"message": "Login successful"}), 200
    else:
        return jsonify({"message": "Invalid credentials"}), 401
