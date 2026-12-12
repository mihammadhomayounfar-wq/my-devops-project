from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
        <head>
            <title>Mohammad Homayounfar</title>
            <style>
                body
		{
		font-family: Arial;
		text-align: center;
		margin-top: 50px;
		background-color: #f4f4f4;
		}
                h1
		{
		color: #333;
		}
                p
		{
		color: #666; font-size: 18px;
		}
            </style>
        </head>
        <body>
            <h1>Welcome to My Portfolio</h1>
            <p>Hi, I'm Mohammad. I am a Software Engineering student learning DevOps.</p>
            <p>I build things with Python, Docker, and Git.</p>
        </body>
    </html>
    """


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
