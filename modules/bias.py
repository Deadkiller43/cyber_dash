import pandas as pd
import random

def simulate_ai_decisions(n=10):
    applicants = [f"Applicant {i+1}" for i in range(n)]
    decisions = [random.choice(["Approved", "Rejected"]) for _ in range(n)]
    flagged = [random.choice([True, False, False]) for _ in range(n)]  # mostly safe, sometimes flagged

    return pd.DataFrame({
        "applicant": applicants,
        "decision": decisions,
        "flagged": flagged
    })
