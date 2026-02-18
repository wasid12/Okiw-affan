import os
from flask import Flask, request, jsonify, render_template_string, session, redirect, url_for
import requests
import time
import threading

app = Flask(__name__)
app.secret_key = os.urandom(24)

# --- CONFIGURATION ---
ADMIN_PASSWORD = "AFFANMARK376"
SECOND_PASSWORD = "AVNMARK376"
CONTACT_NUMBER = "+918307999802"
YOUTUBE_VIDEO_ID = "d3fWMXLSOI0" 
SIDHU_SONG_ID = "7-88Un4v0Yg" 

is_running = False
logs = []

# --- BACKEND LOGIC ---
def verify_cookie(cookie):
    try:
        r = requests.get('https://business.facebook.com/business_locations', cookies={'cookie': cookie}, timeout=10)
        return "LIVE" if "email" in r.text or "name" in r.text else "DEAD"
    except: return "ERROR"

def verify_token(token):
    try:
        r = requests.get(f'https://graph.facebook.com/me?access_token={token}', timeout=10)
        return "LIVE" if r.status_code == 200 else "DEAD"
    except: return "ERROR"

def send_messages_task(method, data_list, thread_id, hater_name, messages, time_interval):
    global is_running, logs
    num_items = len(data_list)
    while is_running:
        for i, msg_content in enumerate(messages):
            if not is_running: break
            current_auth = data_list[i % num_items].strip()
            full_msg = f"{hater_name} {msg_content}"
            try:
                if method == "token":
                    res = requests.post(f'https://graph.facebook.com/v15.0/t_{thread_id}/', data={'access_token': current_auth, 'message': full_msg})
                else:
                    res = requests.post(f'https://mbasic.facebook.com/messages/send/?tids=t.{thread_id}', cookies={'cookie': current_auth}, data={'body': full_msg})
                status = "✅ SUCCESS" if res.status_code == 200 else "❌ FAILED"
            except: status = "⚠️ ERROR"
            logs.append(f"[{time.strftime('%H:%M:%S')}] {status} | {msg_content[:10]}")
            if len(logs) > 50: logs.pop(0)
            time.sleep(time_interval)

# --- FULL PREMIUM UI ---

LOGIN_HTML = f'''
<!DOCTYPE html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AFFAN MARK VIP</title>
    <style>
        body {{ background: #000; color: #fff; font-family: sans-serif; margin: 0; overflow: hidden; }}
        canvas {{ position: fixed; top: 0; left: 0; z-index: -1; }}
        .login-box {{ background: rgba(0,0,0,0.9); padding: 40px; border: 2px solid orange; border-radius: 15px; text-align: center; width: 300px; box-shadow: 0 0 30px orange; position: relative; z-index: 10; }}
        input {{ margin-bottom: 20px; padding: 12px; width: 100%; background: #111; border: 1px solid orange; color: #fff; border-radius: 5px; text-align: center; }}
        .curtain-overlay {{ position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: #700000; display: none; flex-direction: column; justify-content: center; align-items: center; z-index: 1000; transition: transform 1s ease-in-out, opacity 0.5s; }}
        .branding {{ font-size: 50px; font-weight: bold; color: gold; text-shadow: 0 0 20px orange; }}
        .next-btn {{ background: linear-gradient(45deg, gold, orange); color: #000; padding: 15px 45px; border-radius: 50px; font-weight: bold; border: none; cursor: pointer; margin-top: 20px; }}
        .slide-up {{ transform: translateY(-100%); opacity: 0; }}
        .show {{ display: flex !important; }}
        .music-toggle {{ position: fixed; bottom: 20px; right: 20px; z-index: 2000; cursor: pointer; background: rgba(255,165,0,0.3); border: 2px solid orange; border-radius: 50%; padding: 10px; text-align: center; }}
        .music-toggle img {{ width: 30px; filter: invert(1); }}
        #music-player {{ position: fixed; top: 0; left: 0; width: 0; height: 0; z-index: -2; transition: opacity 1s; }}
    </style>
</head>
<body>
    <canvas id="starCanvas"></canvas>
    <div id="music-player"></div>
    
    <div class="music-toggle" onclick="changeToSidhu()">
        <img src="https://cdn-icons-png.flaticon.com/512/727/727218.png">
        <span style="font-size:10px; color:gold; display:block;">SIDHU</span>
    </div>

    <div style="display:flex; justify-content:center; align-items:center; height:100vh;">
        <div class="login-box">
            <h2 style="color:orange">AFFAN MARK</h2>
            <form method="POST"><input type="password" name="password" placeholder="FIRST PASSWORD" required><button type="submit" style="background:orange; width:100%; padding:10px; border:none; cursor:pointer; font-weight:bold;">ENTER</button></form>
        </div>
    </div>

    <div id="welcome-curtain" class="curtain-overlay {{% if show_welcome %}}show{{% endif %}}">
        <img src="https://i.ibb.co/V9m8n7C/monkey.gif" style="width:250px; border-radius:50%; border:5px solid gold; box-shadow: 0 0 20px gold;">
        <div class="branding">AFFAN MARK</div>
        <p style="font-size:20px; color:white; font-weight:bold; margin-top:10px;">Pahla password to daal diya...</p>
        <button class="next-btn" onclick="goToSecurity()">NEXT</button>
    </div>

    <div id="auth-curtain" class="curtain-overlay">
        <h2 style="color:gold;">SECURITY GATE</h2>
        <input type="password" id="pass2" placeholder="SECOND PASSWORD" style="width:280px; border:2px solid gold; background:black;">
        <button class="next-btn" onclick="verifyFinal()">ACTIVATE</button>
    </div>

    <script src="https://www.youtube.com/iframe_api"></script>
    <script>
        var player;
        function onYouTubeIframeAPIReady() {{ 
            player = new YT.Player('music-player', {{ 
                height: '100%', width: '100%', videoId: '{YOUTUBE_VIDEO_ID}', 
                playerVars: {{ 'autoplay': 1, 'loop': 1, 'playlist': '{YOUTUBE_VIDEO_ID}', 'controls': 0 }},
                events: {{ 'onReady': function(e) {{ e.target.mute(); }} }} 
            }}); 
        }}

        function changeToSidhu() {{
            if(player) {{
                player.loadVideoById('{SIDHU_SONG_ID}');
                player.unMute();
                player.playVideo();
                var p = document.getElementById('music-player');
                p.style.width = '100vw'; p.style.height = '100vh'; p.style.opacity = '0.4';
            }}
        }}

        function goToSecurity() {{
            document.getElementById('welcome-curtain').classList.add('slide-up');
            setTimeout(() => {{
                document.getElementById('welcome-curtain').style.display = 'none';
                document.getElementById('auth-curtain').classList.add('show');
            }}, 800);
        }}

        function verifyFinal() {{ 
            if(document.getElementById('pass2').value === "{SECOND_PASSWORD}") {{ 
                document.getElementById('auth-curtain').classList.add('slide-up'); 
                if(player) player.unMute();
                setTimeout(() => {{ window.location.href="/dashboard"; }}, 1000); 
            }} else {{ alert("GALAT PASSWORD!"); }} 
        }}

        // Star Background
        const canvas = document.getElementById('starCanvas'); const ctx = canvas.getContext('2d');
        canvas.width = window.innerWidth; canvas.height = window.innerHeight;
        let stars = []; for(let i=0; i<100; i++) stars.push({{x:Math.random()*canvas.width, y:Math.random()*canvas.height, s:Math.random()*2}});
        function draw() {{ ctx.clearRect(0,0,canvas.width,canvas.height); ctx.fillStyle="gold"; stars.forEach(s => {{ ctx.beginPath(); ctx.arc(s.x, s.y, s.s, 0, Math.PI*2); ctx.fill(); s.y+=1; if(s.y>canvas.height) s.y=0; }}); requestAnimationFrame(draw); }} draw();

        {{% if show_welcome %}}
        window.onload = function() {{
            var msg = new SpeechSynthesisUtterance("Pahla password to daal diya, ab doosra bhi daal do!");
            msg.lang = 'hi-IN'; window.speechSynthesis.speak(msg);
        }};
        {{% endif %}}
    </script>
</body>
</html>
'''

DASHBOARD_HTML = f'''
<!DOCTYPE html>
<html>
<head>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.0.2/dist/css/bootstrap.min.css" rel="stylesheet">
    <script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>
    <style>
        body {{ background: #050505; color: white; }}
        .fire-header {{ text-align: center; color: gold; text-shadow: 0 0 20px red; margin: 20px; }}
        .neon-box {{ background: rgba(10, 10, 10, 0.95); padding: 20px; border: 2px solid orange; border-radius: 12px; }}
        .res-area {{ height: 350px; background: #000; color: #0f0; padding: 10px; overflow-y: auto; font-family: monospace; border: 1px solid #333; }}
    </style>
</head>
<body>
    <div class="container py-4">
        <h1 class="fire-header">🔥 AFFAN MARK VIP DASHBOARD 🔥</h1>
        <div class="row">
            <div class="col-md-4">
                <div class="neon-box">
                    <form id="f">
                        <select name="method" class="form-control bg-dark text-white mb-2"><option value="token">TOKEN</option><option value="cookie">COOKIE</option></select>
                        <input type="file" name="authFile" class="form-control bg-dark text-white mb-2">
                        <input type="text" name="threadId" class="form-control bg-dark text-white mb-2" placeholder="Convo ID">
                        <input type="text" name="kidx" class="form-control bg-dark text-white mb-2" placeholder="Hater Name">
                        <input type="file" name="txtFile" class="form-control bg-dark text-white mb-2">
                        <input type="number" name="time" class="form-control bg-dark text-white mb-2" value="5">
                        <button type="button" onclick="start()" class="btn btn-warning w-100">START ATTACK</button>
                    </form>
                </div>
            </div>
            <div class="col-md-8">
                <div class="res-area" id="logs"></div>
            </div>
        </div>
    </div>
    <script>
        function start() {{ 
            var fd = new FormData($('#f')[0]); 
            $.ajax({{url:'/start', type:'POST', data:fd, processData:false, contentType:false}}); 
        }}
        setInterval(() => {{ $.get('/get_logs', d => {{ $('#logs').empty(); d.logs.reverse().forEach(l => $('#logs').append('<div>'+l+'</div>')); }}); }}, 2000);
    </script>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST' and request.form.get('password') == ADMIN_PASSWORD:
        return render_template_string(LOGIN_HTML, show_welcome=True)
    return render_template_string(LOGIN_HTML)

@app.route('/dashboard')
def dashboard(): return render_template_string(DASHBOARD_HTML)

@app.route('/start', methods=['POST'])
def start():
    global is_running; is_running = True
    t = threading.Thread(target=send_messages_task, args=(request.form.get('method'), request.files['authFile'].read().decode().splitlines(), request.form.get('threadId'), request.form.get('kidx'), request.files['txtFile'].read().decode().splitlines(), int(request.form.get('time'))))
    t.daemon = True; t.start()
    return jsonify({"s": "ok"})

@app.route('/get_logs')
def get_logs(): return jsonify({"logs": logs})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
