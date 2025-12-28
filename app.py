from flask import Flask, render_template, request

app = Flask(__name__, template_folder='.')

@app.route('/')
def index():
    """Renders the home page to create a new countdown."""
    return render_template('index.html')

@app.route('/countdown')
def countdown():
    """Renders the countdown view based on URL parameters."""
    title = request.args.get('title', 'Countdown')
    target_date = request.args.get('date', '')
    return render_template('countdown.html', title=title, target_date=target_date)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)