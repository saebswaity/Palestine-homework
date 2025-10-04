from flask import Flask, render_template

app = Flask(__name__, template_folder='../frontend/templates')

@app.route('/')
def hello():
    return render_template('index.html')

@app.route('/gaza')
def gaza():
    return render_template('gaza.html')

if __name__ == '__main__':
    app.run(debug=True, port=8653, host='0.0.0.0')