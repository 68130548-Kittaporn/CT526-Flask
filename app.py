from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html", message="HelloFlask!", contacts=['c1','c2', 'c3'])

@app.route('/foo/<name>/<int:age>')
def view(name, age):
    return '%s is %d years old' % (name, age)

if __name__ == "__main__":
    app.run(debug=True)