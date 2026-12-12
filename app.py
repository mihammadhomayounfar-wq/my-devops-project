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
		<img
			src=
			"
				https://roadmap.sh/roadmaps/devops.png
			"
			alt=
			"
				DevOps Roadmap _ a roap map for learning/practicing DevOps
			"
			style=
			"
				max-width: 100%;
				height: auto;
				border-radius: 8px;
				margin-top: 20px;
			"
		>
	</body>
    </html>
    """


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
