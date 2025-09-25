from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to the Clinic Appointment System!"

if __name__ == '__main__':
    app.run(debug=True)

@app.route('/test')
def test():
    return "Test page works!"