#!/usr/bin/env python3
"""
Flask backend for PolicyEngine EMTR Explorer
Calculates net income and effective marginal tax rates for households
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from policyengine_us import Simulation
import numpy as np

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

def create_household_situation(state_code, n_children, employment_income, year=2024):
    """
    Create a household situation for PolicyEngine simulation.

    Args:
        state_code: Two-letter state code (e.g., 'CA', 'TX')
        n_children: Number of children (0-4)
        employment_income: Annual employment income
        year: Tax year (default 2024)

    Returns:
        dict: Situation dictionary for Simulation
    """
    situation = {
        "people": {
            "parent": {
                "age": {str(year): 35},
                "employment_income": {str(year): float(employment_income)},
            },
        },
        "families": {
            "family": {
                "members": ["parent"],
            }
        },
        "spm_units": {
            "spm_unit": {
                "members": ["parent"],
            }
        },
        "households": {
            "household": {
                "members": ["parent"],
                "state_code": {str(year): state_code},
            }
        },
    }

    # Add children with ages 5, 7, 9, 11
    for i in range(n_children):
        child_id = f"child_{i+1}"
        situation["people"][child_id] = {
            "age": {str(year): 5 + i * 2},
        }
        situation["families"]["family"]["members"].append(child_id)
        situation["spm_units"]["spm_unit"]["members"].append(child_id)
        situation["households"]["household"]["members"].append(child_id)

    return situation

def calculate_household_outcomes(state_code, n_children, employment_income):
    """
    Calculate household outcomes for a given income level.

    Returns:
        dict: Contains net_income and breakdown of income components
    """
    try:
        situation = create_household_situation(state_code, n_children, employment_income)
        sim = Simulation(situation=situation)

        # Calculate income and tax components
        results = {
            "employment_income": float(employment_income),
            "household_net_income": float(sim.calculate("household_net_income", 2024)[0]),

            # Benefits
            "snap": float(sim.calculate("snap", 2024)[0]),
            "eitc": float(sim.calculate("eitc", 2024).sum()),
            "ctc": float(sim.calculate("ctc", 2024).sum()),
            "medicaid_value": 0.0,

            # Taxes
            "income_tax": float(sim.calculate("income_tax", 2024).sum()),
            "payroll_tax": 0.0,
        }

        return results
    except Exception as e:
        print(f"Error in calculate_household_outcomes: {e}")
        import traceback
        traceback.print_exc()
        raise

@app.route('/api/calculate', methods=['POST'])
def calculate():
    """
    Calculate net income profile across income range.

    Request body:
        {
            "state": "CA",
            "children": 2,
            "min_income": 0,
            "max_income": 100000,
            "step": 2500
        }

    Returns:
        JSON array of income points with net income, EMTR, and program breakdown
    """
    try:
        data = request.json
        state_code = data.get('state', 'CA')
        n_children = int(data.get('children', 2))
        min_income = int(data.get('min_income', 0))
        max_income = int(data.get('max_income', 100000))
        step = int(data.get('step', 2500))

        # Validate inputs
        if n_children < 0 or n_children > 4:
            return jsonify({"error": "Children must be between 0 and 4"}), 400

        # Limit calculation size to prevent memory issues
        incomes = np.arange(min_income, max_income + 1, step)
        if len(incomes) > 50:
            return jsonify({"error": "Too many data points. Please reduce range or increase step size."}), 400

        results = []

        # Calculate for each income level
        for i, income in enumerate(incomes):
            print(f"Calculating for income {income} ({i+1}/{len(incomes)})")
            outcome = calculate_household_outcomes(state_code, n_children, income)

            # Calculate EMTR using small delta
            delta = 1000
            if income + delta <= max_income:
                outcome_high = calculate_household_outcomes(state_code, n_children, income + delta)
                net_change = outcome_high["household_net_income"] - outcome["household_net_income"]
                emtr = 1.0 - (net_change / delta)
            else:
                emtr = None

            outcome["emtr"] = emtr
            results.append(outcome)

            # Force garbage collection to free memory
            import gc
            gc.collect()

        return jsonify(results)

    except Exception as e:
        print(f"Error in calculate endpoint: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

@app.route('/api/states', methods=['GET'])
def get_states():
    """Return list of available states."""
    states = [
        {"code": "AL", "name": "Alabama"},
        {"code": "AK", "name": "Alaska"},
        {"code": "AZ", "name": "Arizona"},
        {"code": "AR", "name": "Arkansas"},
        {"code": "CA", "name": "California"},
        {"code": "CO", "name": "Colorado"},
        {"code": "CT", "name": "Connecticut"},
        {"code": "DE", "name": "Delaware"},
        {"code": "FL", "name": "Florida"},
        {"code": "GA", "name": "Georgia"},
        {"code": "HI", "name": "Hawaii"},
        {"code": "ID", "name": "Idaho"},
        {"code": "IL", "name": "Illinois"},
        {"code": "IN", "name": "Indiana"},
        {"code": "IA", "name": "Iowa"},
        {"code": "KS", "name": "Kansas"},
        {"code": "KY", "name": "Kentucky"},
        {"code": "LA", "name": "Louisiana"},
        {"code": "ME", "name": "Maine"},
        {"code": "MD", "name": "Maryland"},
        {"code": "MA", "name": "Massachusetts"},
        {"code": "MI", "name": "Michigan"},
        {"code": "MN", "name": "Minnesota"},
        {"code": "MS", "name": "Mississippi"},
        {"code": "MO", "name": "Missouri"},
        {"code": "MT", "name": "Montana"},
        {"code": "NE", "name": "Nebraska"},
        {"code": "NV", "name": "Nevada"},
        {"code": "NH", "name": "New Hampshire"},
        {"code": "NJ", "name": "New Jersey"},
        {"code": "NM", "name": "New Mexico"},
        {"code": "NY", "name": "New York"},
        {"code": "NC", "name": "North Carolina"},
        {"code": "ND", "name": "North Dakota"},
        {"code": "OH", "name": "Ohio"},
        {"code": "OK", "name": "Oklahoma"},
        {"code": "OR", "name": "Oregon"},
        {"code": "PA", "name": "Pennsylvania"},
        {"code": "RI", "name": "Rhode Island"},
        {"code": "SC", "name": "South Carolina"},
        {"code": "SD", "name": "South Dakota"},
        {"code": "TN", "name": "Tennessee"},
        {"code": "TX", "name": "Texas"},
        {"code": "UT", "name": "Utah"},
        {"code": "VT", "name": "Vermont"},
        {"code": "VA", "name": "Virginia"},
        {"code": "WA", "name": "Washington"},
        {"code": "WV", "name": "West Virginia"},
        {"code": "WI", "name": "Wisconsin"},
        {"code": "WY", "name": "Wyoming"},
    ]
    return jsonify(states)

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5001))
    print("Starting PolicyEngine EMTR Explorer backend...")
    print(f"Backend will be available at http://localhost:{port}")
    app.run(debug=True, host='0.0.0.0', port=port)
