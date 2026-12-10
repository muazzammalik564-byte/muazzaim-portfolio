from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Muazzaim Shareef | Portfolio</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        html { scroll-behavior: smooth; }
        body {
            font-family: Arial, Helvetica, sans-serif;
            background: #ffffff;
            color: #202124;
            line-height: 1.6;
        }
        nav {
            width: 100%;
            padding: 20px 8%;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid #eeeeee;
            position: sticky;
            top: 0;
            background: rgba(255,255,255,.96);
        }
        .logo { font-size: 21px; font-weight: 700; color: #111827; }
        nav a { color: #333; text-decoration: none; margin-left: 22px; font-size: 14px; }
        nav a:hover { color: #2563eb; }
        .hero {
            min-height: 570px;
            padding: 75px 8%;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 70px;
            max-width: 1250px;
            margin: auto;
        }
        .hero-text { flex: 1; max-width: 620px; }
        .hello { color: #2563eb; font-weight: 700; letter-spacing: 2px; }
        h1 { font-size: clamp(38px, 5vw, 58px); line-height: 1.12; margin: 12px 0; }
        .role { font-size: 21px; color: #555; margin-bottom: 18px; }
        .intro { color: #60656f; font-size: 16px; max-width: 570px; }
        .buttons { display: flex; flex-wrap: wrap; gap: 13px; margin-top: 28px; }
        .btn {
            display: inline-block; padding: 12px 21px; border-radius: 7px;
            background: #2563eb; color: white; text-decoration: none; font-weight: 600;
        }
        .btn.outline { background: white; color: #2563eb; border: 1px solid #2563eb; }
        .photo-wrap { flex: 0 0 300px; display: flex; justify-content: center; }
        .profile-photo {
            width: 290px; height: 290px; border-radius: 50%;
            object-fit: cover; border: 7px solid #f1f5f9;
            box-shadow: 0 12px 35px rgba(0,0,0,.10);
        }
        section.content { padding: 70px 8%; max-width: 1100px; margin: auto; }
        .section-title { font-size: 30px; margin-bottom: 25px; }
        .about-text { max-width: 800px; color: #5c6370; }
        .cards { display: grid; grid-template-columns: repeat(auto-fit,minmax(220px,1fr)); gap: 18px; }
        .card {
            padding: 22px; border: 1px solid #e8eaf0; border-radius: 12px;
            background: #fff; box-shadow: 0 5px 18px rgba(0,0,0,.035);
        }
        .card h3 { margin-bottom: 8px; font-size: 18px; }
        .card p { color: #626977; }
        .contact a { color: #2563eb; text-decoration: none; overflow-wrap: anywhere; }
        footer { text-align: center; padding: 25px; color: #777; border-top: 1px solid #eee; }
        @media (max-width: 760px) {
            nav { padding: 16px 5%; flex-wrap: wrap; gap: 10px; }
            nav a { margin-left: 12px; }
            .hero { padding: 55px 7%; flex-direction: column-reverse; text-align: center; gap: 35px; }
            .hero-text { display: flex; flex-direction: column; align-items: center; }
            .photo-wrap { flex-basis: auto; }
            .profile-photo { width: 220px; height: 220px; }
            section.content { padding: 55px 7%; }
            .buttons { justify-content: center; }
        }
    </style>
</head>
<body>
    <nav>
        <div class="logo">Muazzaim Shareef</div>
        <div>
            <a href="#home">Home</a>
            <a href="#about">About</a>
            <a href="#skills">Skills</a>
            <a href="#projects">Projects</a>
            <a href="#contact">Contact</a>
        </div>
    </nav>

    <main>
        <div class="hero" id="home">
            <div class="hero-text">
                <div class="hello">HELLO, I'M</div>
                <h1>Muazzaim Shareef</h1>
                <div class="role">Software Engineering Undergraduate | Aspiring Software Developer</div>
                <p class="intro">
                    Passionate about technology, innovation, and building meaningful digital solutions.
                    I am currently studying BS Software Engineering at the University of Gujarat.
                </p>
                <div class="buttons">
                    <a class="btn" href="#contact">Contact Me</a>
                    <a class="btn outline" href="#projects">View My Project</a>
                </div>
            </div>
            <div class="photo-wrap">
                <img class="profile-photo" src="{{ url_for('static', filename='profile.jpeg') }}"
                     alt="Muazzaim Shareef">
            </div>
        </div>

        <section class="content" id="about">
            <h2 class="section-title">About Me</h2>
            <p class="about-text">
                I am a BS Software Engineering student at the University of Gujarat (UOG),
                currently in my 3rd semester. I am learning C++ and Python and developing
                my problem-solving skills. My goal is to become a professional Software Developer
                and build useful software solutions.
            </p>
        </section>

        <section class="content" id="skills">
            <h2 class="section-title">Skills & Experience</h2>
            <div class="cards">
                <div class="card"><h3>Programming Languages</h3><p>C++ · Python</p></div>
                <div class="card"><h3>Technical Experience</h3><p>Truck dispatching · TikTok monetization · Trading</p></div>
                <div class="card"><h3>Interest</h3><p>Traveling and technology</p></div>
            </div>
        </section>

        <section class="content" id="projects">
            <h2 class="section-title">My Project</h2>
            <div class="cards">
                <div class="card">
                    <h3>Library Management System</h3>
                    <p>A student project focused on managing library records and information.</p>
                </div>
            </div>
        </section>

        <section class="content contact" id="contact">
            <h2 class="section-title">Contact Me</h2>
            <div class="cards">
                <div class="card"><h3>Email</h3><p><a href="mailto:muazzaimshareef564@gmail.com">muazzaimshareef564@gmail.com</a></p></div>
                <div class="card"><h3>Phone / WhatsApp</h3><p><a href="https://wa.me/923269177182">+92 326 9177182</a></p></div>
                <div class="card"><h3>GitHub</h3><p><a href="https://github.com/muazzammalik564-byte" target="_blank">GitHub Profile</a></p></div>
                <div class="card"><h3>Facebook</h3><p><a href="https://www.facebook.com/profile.php?id=61595646506731" target="_blank">Facebook Profile</a></p></div>
                <div class="card"><h3>LinkedIn</h3><p>Under process</p></div>
                <div class="card"><h3>Location</h3><p>Kot Addu, Pakistan</p></div>
            </div>
        </section>
    </main>
    <footer>© 2026 Muazzaim Shareef. All rights reserved.</footer>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

if __name__ == "__main__":
    app.run(debug=True)
