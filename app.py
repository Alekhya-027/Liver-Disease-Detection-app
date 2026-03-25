from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secret123"

users = {}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        if email in users and users[email]['password'] == password:
            session['user'] = users[email]['username']
            return redirect('/form')
        else:
            return "Invalid credentials"

    return render_template('login.html')

@app.route('/signup', methods=['GET','POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        users[email] = {"username": username, "password": password}

        return redirect('/login')

    return render_template('signup.html')

@app.route('/form')
def form():
    if 'user' not in session:
        return redirect('/login')
    return render_template('form.html')

@app.route('/results', methods=['POST'])
def results():
    tb = float(request.form['tb'])
    sgpt = float(request.form['sgpt'])

    if tb > 1.2 or sgpt > 40:
        prediction = "Liver Disease Detected"
    else:
        prediction = "No Liver Disease"

    return render_template('result.html', prediction=prediction)

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)