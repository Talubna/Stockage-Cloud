from flask import Flask

def create():
    app = Flask(__name__)
    
    @app.route("/")
    def index():
        return "<h1>Bonjour, bonjour !</h1>"
    
    return app