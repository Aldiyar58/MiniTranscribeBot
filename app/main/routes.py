from flask import render_template, jsonify, url_for
from app.main import bp


@bp.route('/')
def index():
    return render_template('index.html')


@bp.route('/login')
def login_page():
    return render_template('login.html')

# @bp.get('/get/posts')
# def return_posts():
#     posts = Post.get_all_post()
#     return jsonify(list(map(lambda x: dict(id=x.id, title=x.title, content=x.content), posts)))
