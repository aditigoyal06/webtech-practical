from flask import Flask, render_template
# Create Flask application
app = Flask(__name__)
# Home Page Route
@app.route('/')
def home():
    return render_template('index.html')
# About Page Route
@app.route('/about')
def about():
    return render_template('about.html')
# Run Flask Application
if __name__ == '__main__':
    app.run(debug=True)