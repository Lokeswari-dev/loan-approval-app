from flask import Flask, render_template, request
from backend.loan_logic import loan_approval_with_reasons

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/apply', methods=['POST'])
def apply():
    salary = int(request.form['salary'])
    credit_score = int(request.form['credit_score'])
    employment_status = request.form['employment_status']

    status, reasons = loan_approval_with_reasons(
        salary, credit_score, employment_status
    )

    return render_template(
        'index.html',
        status=status,
        reasons=reasons
    )

if __name__ == '__main__':
    app.run(debug=True)
