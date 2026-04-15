from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Welcome to My Cloud Application</h1><p>Deployed using PaaS (Render)</p>"

if __name__ == '__main__':
    app.run()