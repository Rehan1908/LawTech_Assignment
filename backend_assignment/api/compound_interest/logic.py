import math

def solve_compound_interest_rate(principal, amount, time_years):
    steps = []

    steps.append({
        "step_number": 1,
        "description": "Start with the Compound Interest formula.",
        "formula": "A = P(1 + r)ⁿ",
        "values": {"A": amount, "P": principal, "n": time_years}
    })

    steps.append({
        "step_number": 2,
        "description": "Rearrange the formula to isolate the rate (r).",
        "formula": "(A/P)¹/ⁿ - 1 = r"
    })

    frac = amount / principal
    steps.append({
        "step_number": 3,
        "description": "Substitute the values and simplify the fraction.",
        "calculation": f"{amount} / {principal} = {frac}",
        "value": round(frac, 2)
    })

    root = math.pow(frac, 1/time_years)
    rate = root - 1
    steps.append({
        "step_number": 4,
        "description": "Calculate the root and then subtract one.",
        "calculation": f"({frac})¹/{time_years} - 1 = {round(rate, 2)}",
        "value": round(rate, 2)
    })

    percent = rate * 100
    steps.append({
        "step_number": 5,
        "description": "Convert to percentage and present the final rate.",
        "final_answer": f"{round(percent, 2)}%",
        "highlight": True
    })

    return {"solution_steps": steps}
