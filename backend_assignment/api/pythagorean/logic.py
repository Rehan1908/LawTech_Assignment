import math

def solve_pythagorean_triplet(a, b, c):
    steps = []
    
    if c is None and a is not None and b is not None:
        c_sq = a**2 + b**2
        c_result = math.sqrt(c_sq)
        steps.append({
            "step_number": 1,
            "description": "Start with the Pythagorean theorem.",
            "equation": "a² + b² = c²"
        })
        steps.append({
            "step_number": 2,
            "description": "Substitute the known values.",
            "equation": f"{a}² + {b}² = c²",
            "values": {"a": a, "b": b}
        })
        steps.append({
            "step_number": 3,
            "description": "Calculate the squares and sum them.",
            "equation": f"{a**2} + {b**2} = c²",
            "intermediate_result": a**2 + b**2
        })
        steps.append({
            "step_number": 4,
            "description": "Take the square root of both sides to find c.",
            "equation": f"c = √({a**2 + b**2})",
            "final_value": round(c_result, 2)
        })

    return {"solution_steps": steps}
