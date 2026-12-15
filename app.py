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
			color: #666;
			font-size: 18px;
		}

		#roadmap-frame
		{
			width:		24%;
			height:		530px;
			overflow-y:	auto;
			direction:	ltr;

			display:	block;
			margin-left:	30px;
			margin-right:	auto;
			margin-top:	30px;

			border:		3px solid #ccc;
			border-radius:	8px;
			background:	red;
			cursor:		pointer;
			transition:	width 0.3s ease;
		}

		#roadmap-frame.big
		{
			width:		85%;
			height:		40%;

			margin-left:	auto;
			margin-right:	auto;
			margin-top:	60px;
		}

		#roadmap-img
		{
			width: 100%;
			height: auto;
			display: block;
			direction: ltr;
		}


            </style>
        </head>
        <body>
            <h1>Welcome to My Portfolio</h1>
            <p>Hi, I'm Mohammad. I am a Software Engineering student learning DevOps.</p>
            <p>I build things with Python, Docker, and Git.</p>
            <p>My DevOps Roadmap (click to enlarge):</p>

		<div id="roadmap-frame" onclick="this.classList.toggle('big')">
			<img
				id="roadmap-img"
				src="https://roadmap.sh/roadmaps/devops.png"
				alt="DevOps Roadmap"
			>
		</div>

        </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
