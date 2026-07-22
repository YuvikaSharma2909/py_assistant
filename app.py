from flask import Flask, render_template, request, jsonify, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

import datetime
import random
import os
import webbrowser
import wikipedia
import time

from groq import Groq

# ================= GROQ AI =================

client = Groq(api_key="your grok api is here")

# ================= APP CONFIG =================

app = Flask(__name__)
app.secret_key = "your_secret_key_here"

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///assistant.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ================= DATABASE MODELS =================

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)


class ChatHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100))
    message = db.Column(db.Text)
    response = db.Column(db.Text)
    timestamp = db.Column(db.DateTime, default=datetime.datetime.utcnow)

# ================= CREATE DB =================

with app.app_context():
    db.create_all()

# ================= AI FUNCTION (GROQ) =================

def ask_ai(prompt):
    try:
        response = client.chat.completions.create(
            messages=[
                {"role": "user", "content": prompt}
            ],
            model="llama-3.1-8b-instant"
        )
        return response.choices[0].message.content

    except Exception as e:
        print("GROQ ERROR:", str(e))
        return "AI is currently unavailable. Please try again."

# ================= COMMAND PROCESSOR =================

def process_command(command):
    command = command.lower()

    # ===== EXIT =====
    if "bye" in command or "exit" in command:
        return "Goodbye!"

    # ===== SMALL TALK =====
    responses = {
        "hello": "Hello! How are you?",
        "how are you": "I'm fine! How can I help you?",
        "what are you doing": "Just helping you!",
        "who are you": "I am your AI Assistant!",
        "your name": "People call me PY Assistant."
    }

    for key in responses:
        if key in command:
            return responses[key]

    # ===== TIME =====
    if "time" in command:
        return datetime.datetime.now().strftime("The time is %I:%M %p")

    # ===== DATE =====
    if "date" in command:
        return datetime.datetime.now().strftime("Today's date is %d %B %Y")

    # ===== WEATHER =====
    if "weather" in command:
        city = command.replace("weather in", "").replace("weather", "").strip()
        if city:
            webbrowser.open(f"https://wttr.in/{city}")
            return f"Showing weather for {city}"
        return "Please provide a city name."

    # ===== WIKIPEDIA =====
    if "who is" in command or "what is" in command:
        topic = command.replace("who is", "").replace("what is", "").strip()
        try:
            return wikipedia.summary(topic, sentences=2, auto_suggest=True)
        except wikipedia.exceptions.DisambiguationError as e:
            return f"Be more specific. Example: {e.options[0]}"
        except wikipedia.exceptions.PageError:
            return ask_ai(command)
        except:
            return ask_ai(command)

    # ===== YOUTUBE =====
    if "play" in command:
        try:
            import pywhatkit
            song = command.replace("play", "").strip()
            pywhatkit.playonyt(song)
            return f"Playing {song} on YouTube"
        except:
            return "Cannot play YouTube right now."

    # ===== OPEN APPS =====
    apps = {
        "notepad": "notepad",
        "calculator": "calc",
        "calc": "calc",
        "paint": "mspaint",
        "camera": "start microsoft.windows.camera:",
        "file": "C:\\Windows\\explorer.exe",
        "explorer": "C:\\Windows\\explorer.exe",
        "cmd": "cmd",
        "command prompt": "cmd"
    }

    for app_name in apps:
        if app_name in command:
            try:
                os.system(apps[app_name])
                return f"Opening {app_name}"
            except:
                return f"Cannot open {app_name}"

    # ===== WEBSITES =====
    if "open google" in command:
        webbrowser.open("https://www.google.com")
        return "Opening Google"

    if "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube"

    if "open instagram" in command:
        webbrowser.open("https://www.instagram.com")
        return "Opening Instagram"

    # ===== MOTIVATION =====
    if "motivate" in command or "motivation" in command:
        quotes = [
            "Believe in yourself.",
            "Success comes to those who work hard.",
            "Every day is a new beginning.",
            "Push yourself.",
            "Dream big."
        ]
        return random.choice(quotes)

    # ===== JOKES =====
    if "joke" in command:
        jokes = [
            "Why was the computer cold? Because it left its Windows open!",
            "Why don't robots panic? Because they have steel nerves!",
            "Why do programmers prefer dark mode? Because light attracts bugs!"
        ]
        return random.choice(jokes)

    # ===== AI FALLBACK =====
    return ask_ai(command)

# ================= ROUTES =================

@app.route("/")
def home():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("index.html", username=session["user"])

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if User.query.filter_by(username=username).first():
            return "Username already exists!"

        user = User(
            username=username,
            password=generate_password_hash(password)
        )

        db.session.add(user)
        db.session.commit()

        return redirect(url_for("login"))

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            session["user"] = username
            return redirect(url_for("home"))

        return "Invalid credentials"

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

@app.route("/ask", methods=["POST"])
def ask():
    if "user" not in session:
        return jsonify({"response": "Please login first."})

    time.sleep(0.3)

    data = request.json
    message = data.get("message", "")

    response = process_command(message)

    chat = ChatHistory(
        username=session["user"],
        message=message,
        response=response
    )

    db.session.add(chat)
    db.session.commit()

    return jsonify({"response": response})

@app.route("/history")
def history():
    if "user" not in session:
        return redirect(url_for("login"))

    chats = ChatHistory.query.filter_by(
        username=session["user"]
    ).order_by(ChatHistory.timestamp.desc()).all()

    return jsonify([
        {
            "id": c.id,
            "message": c.message,
            "response": c.response,
            "time": c.timestamp.strftime("%d-%m-%Y %I:%M %p")
        }
        for c in chats
    ])

@app.route("/delete_chat/<int:chat_id>", methods=["DELETE"])
def delete_chat(chat_id):
    chat = ChatHistory.query.get(chat_id)
    if chat:
        db.session.delete(chat)
        db.session.commit()
    return jsonify({"success": True})

@app.route("/clear_history", methods=["DELETE"])
def clear_history():
    if "user" not in session:
        return jsonify({"success": False})

    ChatHistory.query.filter_by(username=session["user"]).delete()
    db.session.commit()

    return jsonify({"success": True})

# ================= RUN =================
import os

if __name__ == "__main__":
    print("AI Assistant Running...")
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)