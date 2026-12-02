import os
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
from config import get_db_connection
from services.advisory import get_advisory
from services.weather import get_weather
from services.disease import predict_disease

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "development-secret-change-me")
app.config["UPLOAD_FOLDER"] = "static/uploads"
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
ALLOWED = {"png", "jpg", "jpeg", "webp"}

def logged_in():
    return bool(session.get("farmer_id"))

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        name=request.form.get("name","").strip()
        email=request.form.get("email","").strip().lower()
        password=request.form.get("password","")
        if not name or not email or len(password)<8:
            flash("Enter name/email and a password of at least 8 characters.","error")
            return render_template("register.html")
        conn=get_db_connection()
        if not conn:
            flash("Cannot connect to MySQL. Check .env settings.","error")
            return render_template("register.html")
        try:
            cur=conn.cursor()
            cur.execute("INSERT INTO farmers(name,email,password_hash,phone,location,preferred_language) VALUES(%s,%s,%s,%s,%s,%s)",
                (name,email,generate_password_hash(password),request.form.get("phone"),request.form.get("location"),request.form.get("language","English")))
            conn.commit()
            flash("Account created. Please log in.","success")
            return redirect(url_for("login"))
        except Exception:
            conn.rollback()
            flash("Registration failed. The email may already exist.","error")
        finally:
            conn.close()
    return render_template("register.html")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method=="POST":
        conn=get_db_connection()
        if not conn:
            flash("Cannot connect to MySQL. Check .env settings.","error")
            return render_template("login.html")
        try:
            cur=conn.cursor(dictionary=True)
            cur.execute("SELECT * FROM farmers WHERE email=%s",(request.form.get("email","").lower(),))
            farmer=cur.fetchone()
            if farmer and check_password_hash(farmer["password_hash"],request.form.get("password","")):
                session["farmer_id"]=farmer["id"]
                session["farmer_name"]=farmer["name"]
                return redirect(url_for("dashboard"))
            flash("Invalid email or password.","error")
        finally:
            conn.close()
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

@app.route("/dashboard")
def dashboard():
    if not logged_in(): return redirect(url_for("login"))
    return render_template("dashboard.html", farmer_name=session.get("farmer_name"))

@app.route("/chat", methods=["GET","POST"])
def chat():
    if not logged_in(): return redirect(url_for("login"))
    answer=intent=question=None
    if request.method=="POST":
        question=request.form.get("question","").strip()
        if question:
            answer,intent=get_advisory(question)
            conn=get_db_connection()
            if conn:
                try:
                    cur=conn.cursor()
                    cur.execute("INSERT INTO queries(farmer_id,question,intent,answer) VALUES(%s,%s,%s,%s)",
                                (session["farmer_id"],question,intent,answer))
                    conn.commit()
                finally: conn.close()
    return render_template("chat.html",answer=answer,intent=intent,question=question or "")

@app.route("/weather", methods=["GET","POST"])
def weather():
    if not logged_in(): return redirect(url_for("login"))
    city=request.form.get("city","").strip() if request.method=="POST" else ""
    result=get_weather(city) if city else None
    return render_template("weather.html",city=city,result=result)

@app.route("/disease", methods=["GET","POST"])
def disease():
    if not logged_in(): return redirect(url_for("login"))
    result=None
    if request.method=="POST":
        f=request.files.get("image")
        if not f or not f.filename: flash("Choose an image.","error")
        elif "." not in f.filename or f.filename.rsplit(".",1)[1].lower() not in ALLOWED: flash("Use PNG, JPG, JPEG or WEBP.","error")
        else:
            filename=secure_filename(f.filename)
            f.save(os.path.join(app.config["UPLOAD_FOLDER"],filename))
            result=predict_disease(os.path.join(app.config["UPLOAD_FOLDER"],filename))
            result["filename"]=filename
    return render_template("disease.html",result=result)

@app.route("/api/advisory",methods=["POST"])
def advisory_api():
    data=request.get_json(silent=True) or {}
    question=(data.get("question") or "").strip()
    if not question: return jsonify({"error":"question is required"}),400
    answer,intent=get_advisory(question)
    return jsonify({"intent":intent,"answer":answer})

if __name__=="__main__":
    app.run(debug=True)
