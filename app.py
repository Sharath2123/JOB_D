from flask import Flask, render_template, request,redirect,Blueprint
from flask_bcrypt import Bcrypt
import pymysql
from helper.predict import predict_salary, get_countries, get_education_levels
from helper.explore import get_dummy_chart_data

app = Flask(__name__)
app.secret_key = "Sharath@FLASK@2025"
bcrypt = Bcrypt(app)
# Jobs = [
#     {
#         'id':'1',
#         'title':'(Data) Analyst',
#         'location':'Bangaluru,India',
#         'salary':'Rs.10,00,000'
#     },
#     {
#         'id':'2',
#         'title':'ML Engineer',
#         'location':'Delhi,India'
#     },
#     {
#         'id':'3',
#         'title':'Frontend Engineer',
#         'location':'Remote',
#         'salary':'Rs.6,00,000'
#     },
#     {
#         'id':'4',
#         'title':'Backend Engineer',
#         'location':'San Francisco, USA',
#         'salary':'$120,000'
#     }
# ]

db = pymysql.connect(
    host="localhost",
    user="root",
    password="Sharaths@ROOT",
    database="mydatabase"
)


@app.route('/home')
def hello():
    cursor = db.cursor(pymysql.cursors.DictCursor)
    cursor.execute("SELECT * FROM JOBS")
    Jobs = cursor.fetchall()
    return render_template('home.html',jobs=Jobs)

@app.route('/about')
def call():
    return render_template('about.html')

@app.route('/Salary_pred')
def sal():
    return render_template("main.py")

@app.route('/', methods=['GET','POST'])
def reg():
    if request.method=="POST":
        email = request.form['email']
        password = bcrypt.generate_password_hash(request.form['password']).decode('utf-8')

        cursor = db.cursor()
        cursor.execute("INSERT INTO USER (email,password) values (%s,%s)",(email,password))
        db.commit()
        return redirect("/login")
    return render_template('register.html')

@app.route("/login",methods=["GET","POST"])
def logg():
    if request.method=="POST":
        email = request.form['email']
        password_input = request.form['password']

        cursor = db.cursor(pymysql.cursors.DictCursor)
        cursor.execute("SELECT * FROM USER WHERE email = %s",(email,))
        user = cursor.fetchone()

        if user and bcrypt.check_password_hash(user['password'],password_input):
            return redirect("/home")
        else:
            return "Invalid credentials"
    return render_template('login.html')

@app.route('/predict', methods=["GET", "POST"])
def predict():
    if request.method == "POST":
        country = request.form.get("country")
        education = request.form.get("education")
        experience = int(request.form.get("experience"))
        prediction = predict_salary(country, education, experience)
        return render_template("predict.html",
                               countries=get_countries(),
                               education_levels=get_education_levels(),
                               prediction=prediction)
    return render_template("predict.html",
                           countries=get_countries(),
                           education_levels=get_education_levels(),
                           prediction=None)

@app.route('/explore')
def explore():
    data = get_dummy_chart_data()
    return render_template("explore.html", data=data)
        
    
if __name__=='__main__':
    app.run(host='0.0.0.0',debug=True)