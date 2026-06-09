from flask import render_template, jsonify, url_for, request
from app.main import bp


@bp.route('/')
def index():
    return render_template('index.html')


@bp.route('/login')
def login_page():
    return render_template('login.html')


@bp.post('/jobs')
def jobs():
    data = request.get_json()
