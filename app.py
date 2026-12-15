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
					font-family:		Arial;
					text-align:			center;
					margin-top:			50px;
					background-color:	#f4f4f4;
				}

				h1
				{
					color:		#333;
				}

				h2
				{
					margin-top:	40px;
					color:		#333;
				}

				p
				{
					color:		#666;
					font-size:	18px;
				}

				a
				{
					color:				#0066cc;
					text-decoration:	none;
				}

				ul
				{
					display:		inline-block;
					text-align:		left;
				}

				#roadmap-frame
				{
					width:		24%;
					height:		530px;
					overflow-y:	auto;
					direction:	rtl;

					display:	block;
					margin-left:	30px;
					margin-right:	auto;
					margin-top:	60px;

					border:		3px solid #ccc;
					border-radius:	8px;
					background:	white;
					cursor:		pointer;
					transition:	width 1s ease;
				}

				#roadmap-frame.big
				{
					width:		85%;
					height:		auto;

					margin-left:	auto;
					margin-right:	auto;
					margin-top:	60px;
				}

				#roadmap-img
				{
					width:		100%;
					height:		auto;
					display:	block;
					direction:	ltr;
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
		<h2>About Me</h2>
		<p>I am a Software Engineering student at Najafabad Azad University learning DevOps.</p>
		<h2>Skills</h2>
		<ul style="list-style-type:square; line-height:180%">
			<li>	Linux		</li>
			<li>	Git		</li>
			<li>	Docker		</li>
			<li>	Python		</li>
			<li>	Bash		</li>
			<li>	CI/CD		</li>
			<li>	Networking	</li>
		</ul>
		<h2>Projects</h2>
		<p>Automated DevOps Portfolio & CI/CD Pipeline</p>
		<p>
			<a href="https://my-devops-project-1.onrender.com" target="_blank">
				Live Demo
			</a></p>
		<h2>Contact</h2>
		<h3>email:
		<p><a href="mailto:mihammadhomayounfar@gmail.com">
					mihammadhomayounfar@gmail.com
		</a></p>
		</h3>
		
		<h3>GitHub
		<p><a href="https://github.com/mihammadhomayounfar-wq" target="_blank">
					https://github.com/mihammadhomayounfar-wq
		</a></p>
		</h3>
		
        </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)




