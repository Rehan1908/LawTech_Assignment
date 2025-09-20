from flask import Flask, request, jsonify, render_template, send_from_directory
import math
from api.pythagorean.logic import solve_pythagorean_triplet
from api.compound_interest.logic import solve_compound_interest_rate

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/template1/problem1')
def template1_problem1():
    return render_template('template1_problem1.html')


@app.route('/template2/problem1')
def template2_problem1():
    return render_template('template2_problem1.html')


@app.route('/static/images/<filename>')
def serve_image(filename):
    return send_from_directory('static/images', filename)

@app.route('/api/solve/pythagorean', methods=['POST'])
def pythagorean_solver():
    data = request.json
    a = data.get('side_a')
    b = data.get('side_b')
    c = data.get('side_c')
    result = solve_pythagorean_triplet(a, b, c)
    return jsonify(result)

@app.route('/api/solve/compound-interest', methods=['POST'])
def compound_interest_solver():
    data = request.json
    p = data.get('principal')
    amt = data.get('amount')
    t = data.get('time_years')
    result = solve_compound_interest_rate(p, amt, t)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)