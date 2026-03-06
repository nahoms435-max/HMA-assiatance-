from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "hma_key_2026"


announcements_list = [
    {
        "title": "SATURDAY NIGHT ACTIVITY", 
        "content": "Dear students we hope you are having a great day, this week saturday night activity is postponeded to next week thank you!"
    },
    {
        "title": "CTL", 
        "content": "Dear students we hope you are having a great day, we would like to announce coming saturday there will be Club and Service CTL program. regarding that there is no classs, thank you!"
    }
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email').strip().lower()
        if email.endswith('@hmacademy.org'):
            session['user'] = email
            return redirect(url_for('student_hub'))
        return render_template('login_student.html', error="Invalid School Email")
    return render_template('login_student.html')

@app.route('/student_hub')
def student_hub():
    if 'user' not in session: return redirect(url_for('login'))
    return render_template('student_hub.html')

@app.route('/announcements')
def announcements():
    return render_template('announcements.html', news=announcements_list)

@app.route('/admin-post-329i0', methods=['GET', 'POST'])
def admin_panel():
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        if title and content:
            announcements_list.insert(0, {"title": title, "content": content})
            return redirect(url_for('announcements'))
    return render_template('admin.html', news=announcements_list)

@app.route('/delete-announcement/<int:index>')
def delete_announcement(index):
    try:
        announcements_list.pop(index)
    except IndexError:
        pass 
    return redirect(url_for('admin_panel'))

@app.route('/events')
def events():
    return render_template('events.html')

@app.route('/map')
def map_page():
    return render_template('map_page.html')

@app.route('/visitor')
def visitor():
    return render_template('visitor.html')

if __name__ == '__main__':
    app.run(debug=True)