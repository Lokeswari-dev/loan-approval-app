def loan_approval_with_reasons(salary, credit_score, employment_status):
    reasons = []

    if salary < 30000:
        reasons.append("Salary is below 30,000")

    if credit_score < 700:
        reasons.append("Credit score is below 700")

    if employment_status != "Employed":
        reasons.append("Applicant is not employed")

    if not reasons:
        return "Approved", []
    else:
        return "Rejected", reasons
