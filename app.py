from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    
    return """
    <html>
        <body style="background: #0f172a; color: #38bdf8; text-align: center; padding-top: 100px; font-family: sans-serif;">
            <h1>🚀 Hello from Python CI/CD!</h1>
            <p>Deployed successfully on AWS.</p>
        </body>
    </html>
    """

@app.route('/health')
def health():
    return {"status": "healthy"}, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)