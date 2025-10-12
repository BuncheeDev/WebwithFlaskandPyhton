# Flask Web Application - โปรเจกต์เว็บไซต์แนะนำสถานที่ท่องเที่ยว

โปรเจกต์นี้เป็นเว็บแอปพลิเคชันอย่างง่ายที่สร้างด้วย Flask Framework ประกอบด้วยหน้าแนะนำสถานที่ท่องเที่ยว หน้าแสดงเทคโนโลยีที่สนใจ และหน้าแสดงรหัสนักศึกษา

## ข้อมูลโปรเจกต์

- **รหัสนักศึกษา:** 68130712
- **Framework:** Flask (Python Web Framework)
- **Template Engine:** Jinja2

## โครงสร้างโปรเจกต์

```
WebwithFlaskandPyhton/
├── app.py                      # ไฟล์หลักของแอปพลิเคชัน Flask
├── requirements.txt            # รายการ dependencies ที่ต้องใช้
├── README.md                   # เอกสารคู่มือโปรเจกต์
├── CLAUDE.md                   # คำแนะนำสำหรับการพัฒนา
├── templates/                  # โฟลเดอร์เก็บ HTML templates
│   ├── index.html             # หน้าแนะนำสถานที่ท่องเที่ยว
│   ├── tech.html              # หน้าแสดงเทคโนโลยีที่สนใจ
│   └── blog_post.html         # หน้าบล็อก (ตัวอย่าง)
└── static/                     # โฟลเดอร์เก็บไฟล์ static (CSS, รูปภาพ)
    ├── base.css               # Stylesheet หลัก
    └── logo.png.txt           # ไฟล์โลโก้
```

## Routes (เส้นทาง URL)

โปรเจกต์นี้มี 3 routes หลักตามที่กำหนด:

### 1. `/` - หน้าแนะนำสถานที่ท่องเที่ยว
- แสดงข้อมูลสถานที่ท่องเที่ยว "วัดพระแก้ว"
- มีรายละเอียดเกี่ยวกับสถานที่
- แสดงไฮไลท์และเคล็ดลับสำหรับนักท่องเที่ยว
- ใช้ Template: `templates/index.html`

### 2. `/tech` - หน้าแสดงเทคโนโลยีที่สนใจ
- แสดงรายการเทคโนโลยีที่สนใจ เช่น Python, Flask, Machine Learning, Docker
- แสดงข้อมูลแต่ละเทคโนโลยีพร้อมคำอธิบาย
- ใช้ Template: `templates/tech.html`

### 3. `/myid` - แสดงรหัสนักศึกษา
- แสดงรหัสนักศึกษา: 68130712
- ไม่มีการใช้ template (ส่งข้อความธรรมดา)

## หลักการทำงานของ Flask

### 1. การสร้าง Flask Application

```python
from flask import Flask, render_template

app = Flask(__name__)
```

- Import Flask และ render_template จาก flask module
- สร้าง instance ของ Flask application โดยส่ง `__name__` เพื่อบอกตำแหน่งของแอปพลิเคชัน

### 2. การสร้าง Routes (URL Routing)

```python
@app.route("/")
def index():
    return render_template("index.html", attraction=attraction)
```

- ใช้ decorator `@app.route()` เพื่อกำหนดเส้นทาง URL
- Function ที่อยู่ใต้ decorator จะทำงานเมื่อมีการเข้าถึง URL นั้น
- `render_template()` ใช้เพื่อ render HTML template และส่งข้อมูลไปให้

### 3. การส่งข้อมูลไปยัง Template

```python
attraction = {
    "name": "วัดพระแก้ว",
    "location": "กรุงเทพมหานคร",
    "highlights": [...]
}
return render_template("index.html", attraction=attraction)
```

- สร้างข้อมูลในรูปแบบ dictionary หรือ list
- ส่งข้อมูลผ่าน parameters ใน `render_template()`
- Template สามารถเข้าถึงข้อมูลเหล่านี้ได้

### 4. Jinja2 Template Syntax

ในไฟล์ HTML Template สามารถใช้ Jinja2 syntax:

```html
<!-- แสดงค่าตัวแปร -->
<h1>{{ attraction.name }}</h1>

<!-- Loop ผ่าน list -->
{% for highlight in attraction.highlights %}
    <li>{{ highlight }}</li>
{% endfor %}

<!-- Conditional statement -->
{% if user %}
    <p>Welcome {{ user }}</p>
{% endif %}

<!-- สร้าง URL สำหรับ static files -->
<link rel="stylesheet" href="{{ url_for('static', filename='base.css') }}">
```

### 5. การ return ข้อความธรรมดา

```python
@app.route("/myid")
def my_id():
    return "68130712"
```

- สามารถ return string ธรรมดาได้โดยไม่ต้องใช้ template
- Flask จะส่ง response เป็น plain text

## ขั้นตอนการติดตั้งและรันโปรเจกต์

### 1. ติดตั้ง Python

ตรวจสอบว่ามี Python 3.7 ขึ้นไปติดตั้งในเครื่อง:

```bash
python --version
```

### 2. Clone โปรเจกต์

```bash
git clone <repository-url>
cd WebwithFlaskandPyhton
```

### 3. สร้าง Virtual Environment (แนะนำ)

**สำหรับ Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**สำหรับ macOS/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

### 4. ติดตั้ง Dependencies

```bash
pip install -r requirements.txt
```

หรือติดตั้ง Flask โดยตรง:
```bash
pip install flask
```

### 5. รันแอปพลิเคชัน

**วิธีที่ 1: รันด้วย Python**
```bash
python app.py
```

**วิธีที่ 2: รันด้วย Flask CLI**
```bash
flask run
```

**วิธีที่ 3: รันด้วย Debug Mode (สำหรับการพัฒนา)**
```bash
flask run --debug
```

### 6. เข้าใช้งานเว็บไซต์

เปิดเว็บเบราว์เซอร์และเข้าไปที่:

- **หน้าแนะนำสถานที่ท่องเที่ยว:** http://localhost:5000/ หรือ http://127.0.0.1:5000/
- **หน้าเทคโนโลยี:** http://localhost:5000/tech
- **หน้ารหัสนักศึกษา:** http://localhost:5000/myid

## คำอธิบายไฟล์สำคัญ

### app.py

ไฟล์หลักที่ประกอบด้วย:
- การ import modules ที่จำเป็น
- การสร้าง Flask application instance
- การกำหนด routes และ functions
- การรัน Flask development server

### requirements.txt

รายการ Python packages ที่จำเป็น:
```
Flask==3.0.0
Werkzeug==3.0.1
```

### templates/index.html

Template สำหรับหน้าแรก ประกอบด้วย:
- HTML structure
- Jinja2 template syntax
- CSS styles
- การแสดงข้อมูลสถานที่ท่องเที่ยว

### templates/tech.html

Template สำหรับหน้าเทคโนโลยี ประกอบด้วย:
- Grid layout สำหรับแสดงเทคโนโลยีหลายรายการ
- Card design สำหรับแต่ละเทคโนโลยี
- Responsive design

## การพัฒนาเพิ่มเติม

### เพิ่ม Route ใหม่

```python
@app.route("/newpage")
def new_page():
    return render_template("newpage.html")
```

### รับ URL Parameters

```python
@app.route("/user/<name>/<int:age>")
def user_profile(name, age):
    return f"{name} is {age} years old"
```

### รับ Query Parameters

```python
from flask import request

@app.route("/search")
def search():
    query = request.args.get('q')
    return f"Searching for: {query}"
```

### จัดการ Form (POST request)

```python
@app.route("/submit", methods=["GET", "POST"])
def submit_form():
    if request.method == "POST":
        name = request.form.get("name")
        return f"Hello {name}!"
    return render_template("form.html")
```

## Tips และ Best Practices

1. **Debug Mode:** ใช้ debug mode เฉพาะตอน development เท่านั้น
2. **Secret Key:** เปลี่ยน SECRET_KEY ก่อน deploy จริง
3. **Virtual Environment:** ควรใช้ virtual environment เสมอเพื่อแยก dependencies
4. **Template Inheritance:** ใช้ base template เพื่อลดการเขียนโค้ดซ้ำ
5. **Static Files:** เก็บ CSS, JavaScript, รูปภาพไว้ใน folder `static/`

## การ Deploy

สำหรับการ deploy จริง ควรใช้:
- **Production Server:** Gunicorn, uWSGI
- **Web Server:** Nginx, Apache
- **Platform:** Heroku, PythonAnywhere, AWS, Google Cloud

ตัวอย่างการรันด้วย Gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

## ปัญหาที่อาจพบ

### Port ถูกใช้งานอยู่แล้ว

เปลี่ยน port ใน app.py:
```python
app.run(debug=True, host="0.0.0.0", port=8080)
```

### Template ไม่พบ

ตรวจสอบว่าไฟล์อยู่ใน folder `templates/` และชื่อถูกต้อง

### Static files ไม่โหลด

ตรวจสอบการใช้ `url_for()`:
```html
<link rel="stylesheet" href="{{ url_for('static', filename='base.css') }}">
```

## เทคโนโลยีที่ใช้

- **Python 3.x** - ภาษาโปรแกรมหลัก
- **Flask** - Web framework
- **Jinja2** - Template engine
- **HTML5/CSS3** - Frontend
- **Werkzeug** - WSGI utility library

## เอกสารอ้างอิง

- [Flask Official Documentation](https://flask.palletsprojects.com/)
- [Jinja2 Template Documentation](https://jinja.palletsprojects.com/)
- [Python Official Documentation](https://docs.python.org/3/)

## License

This project is created for educational purposes.

---

**สร้างโดย:** นักศึกษารหัส 68130712
**วิชา:** CT526 การโปรแกรมและขั้นตอนวิธี
**Framework:** Flask (Python)
