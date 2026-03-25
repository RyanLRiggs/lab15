from flask import Flask, render_template
from flask_bootstrap import Bootstrap5

app = Flask(__name__)
bootstrap = Bootstrap5(app)

@app.route('/')
def home():
    return """
    <h1>Hello World</h1>
    <p>Genevieve M. : afaik</p>
    <p>Jordan T. : brb</p>
    <p>Sofia R. : imo</p>
    <p>Kevin L. : tbh</p>
    """

@app.route('/Ryan')
def my_template():
    return render_template('template.html', acronym='idk')

if __name__ == '__main__':
    app.run(debug=True)