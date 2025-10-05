from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    make_response,
    jsonify,
)

app = Flask(__name__)

# Session configuration
app.config["SECRET_KEY"] = "your-secret-key-here"

# MySQL configuration (uncomment when ready to use database)
# from flask_mysqldb import MySQL
# app.config['MYSQL_HOST'] = 'localhost'
# app.config['MYSQL_USER'] = 'root'
# app.config['MYSQL_PASSWORD'] = ''
# app.config['MYSQL_DB'] = 'flask'
# mysql = MySQL(app)


@app.route("/")
def index():
    message = "Hello Flask!"
    contacts = ["Alice", "Bob", "Charlie"]
    return render_template("index.html", message=message, contacts=contacts)


@app.route("/blog")
def blog():
    return render_template("blog_post.html")


# URL routing with parameters
@app.route("/user/<name>/<int:age>")
def user_profile(name, age):
    return "%s is %d years old" % (name, age)


# Example with cookie
@app.route("/set-cookie")
def set_cookie():
    resp = make_response(redirect(url_for("index")))
    resp.set_cookie("cookie_name", "cookie_value")
    return resp


# Example with session
@app.route("/login-success")
def login_success():
    session["user"] = "example_user"
    return redirect(url_for("index"))


# JSON API endpoint
@app.route("/api/data")
def return_json():
    num_list = [1, 2, 3, 4, 5]
    num_dict = {"numbers": num_list, "name": "Numbers"}
    return jsonify({"output": num_dict})


# Form handling example (for MySQL integration)
@app.route("/submit", methods=["GET", "POST"])
def submit_form():
    if request.method == "POST":
        details = request.form
        first_name = details.get("fname")
        last_name = details.get("lname")

        # Database insert would go here
        # cursor = mysql.connection.cursor()
        # cursor.execute("INSERT INTO MyUsers(firstName, lastName) VALUES (%s, %s)",
        #                (first_name, last_name))
        # mysql.connection.commit()
        # cursor.close()

        return f"Success! Received: {first_name} {last_name}"
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
