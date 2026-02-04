# PolicyEngine EMTR Explorer

An interactive tool for exploring effective marginal tax rates (EMTRs) and benefit cliffs in the US tax and transfer system.

**Course:** PPD 661: Public Finance and Social Policy
**Institution:** University of Southern California
**Semester:** Spring 2026

## Overview

This lab helps students understand how multiple tax and benefit programs interact to create effective marginal tax rates that can exceed 50%, creating "benefit cliffs" where families lose more in benefits than they gain from additional earnings.

### What You'll Learn

- How to calculate effective marginal tax rates
- Where benefit cliffs occur in the income distribution
- How EMTRs vary across states and family structures
- The equity-efficiency tradeoffs in program design
- How programs like SNAP, EITC, CTC, and Medicaid interact

## System Architecture

The tool consists of two components:

1. **Python Flask Backend (`backend.py`)**: Uses PolicyEngine-US to calculate household outcomes
2. **HTML/JavaScript Frontend (`index.html`)**: Interactive visualization using Chart.js

## Installation

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, or Safari)

### Step 1: Install Python Dependencies

```bash
cd policyenginelab
pip3 install -r requirements.txt
```

This will install:
- `policyengine-us` - US tax-benefit microsimulation model
- `policyengine-core` - Core simulation engine
- `flask` - Web framework for API
- `flask-cors` - Cross-origin resource sharing support
- `numpy` - Numerical computing

### Step 2: Start the Backend Server

```bash
python3 backend.py
```

You should see:
```
Starting PolicyEngine EMTR Explorer backend...
Backend will be available at http://localhost:5001
 * Running on http://127.0.0.1:5001
```

**Important:** Keep this terminal window open while using the application.

### Step 3: Open the Frontend

Open `index.html` in your web browser:

- **Mac:** Double-click `index.html` or drag it to your browser
- **Windows:** Right-click > Open with > Your preferred browser
- **Alternative:** Use `open index.html` (Mac) or `start index.html` (Windows) from command line

The application should load automatically and begin calculating for the default scenario (California, 2 children).

## Using the Tool

### Controls

1. **State**: Select from 10 major states (CA, TX, NY, FL, IL, PA, OH, GA, NC, MI)
2. **Number of Children**: Choose 0-4 children
3. **Maximum Income**: Set the upper bound for analysis (default: $100,000)

### Visualizations

The tool provides three interactive charts:

#### 1. Net Income by Employment Income
- Shows household net income as a function of earnings
- Includes 45° line showing where net equals gross income
- Flatter regions indicate higher EMTRs

#### 2. Effective Marginal Tax Rate (EMTR)
- Shows EMTR at each income level
- Red highlighted regions indicate EMTRs > 50% (benefit cliffs)
- Negative EMTRs indicate EITC phase-in

#### 3. Program Benefits by Income Level
- Shows SNAP, EITC, and CTC benefit amounts
- Helps identify which programs contribute to high EMTRs
- Reveals phase-in and phase-out regions

### Key Findings Section

The tool automatically identifies:
- Number and location of benefit cliffs (EMTR > 50%)
- Highest EMTR and corresponding income level
- Which programs contribute to high EMTRs

### Exporting Data

Click "Export Data" to download a CSV file with all calculated values:
- Employment income
- Household net income
- EMTR
- SNAP benefits
- EITC amount
- CTC amount
- Income tax
- Payroll tax

## How It Works

### Backend API (`backend.py`)

#### Endpoint: `POST /api/calculate`

Calculates net income and EMTRs across an income range.

**Request body:**
```json
{
  "state": "CA",
  "children": 2,
  "min_income": 0,
  "max_income": 100000,
  "step": 2500
}
```

**Response:** Array of objects with:
```json
{
  "employment_income": 30000,
  "household_net_income": 41617.02,
  "emtr": 0.45,
  "snap": 2716.20,
  "eitc": 5426.83,
  "ctc": 4000.00,
  "medicaid_value": 8500.00,
  "income_tax": -9426.83,
  "payroll_tax": 2295.00
}
```

#### How EMTR is Calculated

For each income level $I$, the EMTR is calculated as:

```
EMTR(I) = 1 - [NetIncome(I + Δ) - NetIncome(I)] / Δ
```

where Δ = $1,000.

### Household Modeling Assumptions

The tool models households with:
- One adult parent (age 35)
- 0-4 children (ages 5, 7, 9, 11)
- All income from employment (wages)
- No other income, assets, or deductions beyond standard deduction
- Head of Household filing status (when children present)
- Single filing status (when no children)
- Tax year 2024

### Programs Included

**Federal:**
- Income tax
- Payroll tax (Social Security + Medicare)
- Earned Income Tax Credit (EITC)
- Child Tax Credit (CTC) / Additional Child Tax Credit (ACTC)
- SNAP (Supplemental Nutrition Assistance Program)
- Medicaid (value of coverage)

**State:**
- State income tax
- State EITC supplements (where applicable)
- State Medicaid rules

### Programs NOT Included

- Housing assistance (Section 8 / Housing Choice Vouchers)
- Child care subsidies
- TANF (Temporary Assistance for Needy Families)
- WIC (Women, Infants, and Children)
- School lunch programs
- Utility assistance (LIHEAP)

These omissions mean the tool **underestimates** true EMTRs for many households.

## Troubleshooting

### Backend not starting

**Error:** `ModuleNotFoundError: No module named 'policyengine_us'`

**Solution:** Run `pip3 install -r requirements.txt`

### Frontend shows "Failed to calculate"

**Cause:** Backend not running or CORS issue

**Solution:**
1. Check that `python3 backend.py` is running
2. Check terminal for error messages
3. Try restarting the backend

### Charts not displaying

**Cause:** Browser compatibility or JavaScript disabled

**Solution:**
1. Use Chrome, Firefox, or Safari (not Internet Explorer)
2. Enable JavaScript in browser settings
3. Check browser console (F12) for errors

### Calculations taking too long

**Cause:** Large income range with small step size

**Solution:**
- Reduce maximum income to $50,000-$75,000
- The tool calculates ~40 points by default (step size = 2500)
- Each point requires two simulations (for EMTR calculation)

## Lab Assignment

Complete the exercises in `student_worksheet.pdf`:

1. **Exercise 1:** Baseline exploration (CA, 2 children)
2. **Exercise 2:** Comparing number of children
3. **Exercise 3:** State comparisons
4. **Exercise 4:** Policy design implications
5. **Exercise 5:** Extensions (optional)

### Submission Requirements

1. Completed worksheet (PDF or hard copy)
2. Screenshots of at least 3 different scenarios
3. Exported CSV data for at least 1 scenario

## Understanding the Results

### Interpreting EMTRs

| EMTR Range | Interpretation |
|------------|---------------|
| < 0% | Net income increases MORE than earnings (EITC phase-in) |
| 0-25% | Low effective tax rate (typical for low earners) |
| 25-40% | Moderate effective tax rate |
| 40-50% | High effective tax rate |
| 50-70% | Benefit cliff (losing $0.50-$0.70 per dollar earned) |
| > 70% | Severe benefit cliff (may indicate Medicaid cutoff) |

### Common EMTR Patterns

1. **EITC Phase-in (negative EMTR)**: Below ~$10k-$15k
   - Earning more INCREASES net income by more than earnings
   - Subsidy rate = 34% (1 child) or 40% (2+ children)

2. **EITC Plateau (low EMTR)**: ~$15k-$25k
   - Only payroll tax applies
   - EMTR ≈ 15.3%

3. **EITC Phase-out + SNAP Phase-out (high EMTR)**: ~$25k-$45k
   - EITC phases out at 21.06% rate
   - SNAP phases out at ~24% rate
   - Combined EMTR often 50-60%

4. **Post-EITC (moderate EMTR)**: ~$45k-$70k
   - Primarily income + payroll tax
   - EMTR ≈ 25-35%

5. **CTC Phase-in (negative EMTR)**: Below ~$20k (if low enough income)
   - Refundable portion phases in at 15% rate

### Why Benefit Cliffs Exist

Benefit cliffs are an inherent feature of means-tested programs:

- **Targeting requires phase-outs**: To concentrate benefits on the neediest, they must decline as income rises
- **Multiple programs compound**: When several programs phase out simultaneously, EMTRs stack
- **Cliff vs. slope tradeoff**: Slower phase-outs reduce EMTRs but expand eligibility (higher cost)

This represents the fundamental **equity-efficiency tradeoff** in transfer program design.

## Technical Notes

### PolicyEngine-US

This tool uses [PolicyEngine-US](https://github.com/PolicyEngine/policyengine-us), an open-source microsimulation model of the US tax-benefit system maintained by PolicyEngine.

- **Parameters:** Based on actual law as of 2024
- **Validation:** Extensively tested against IRS TAXSIM and other models
- **Updates:** Parameters updated automatically when laws change

### Accuracy and Limitations

**Strengths:**
- Uses official program rules and parameters
- Accounts for interactions between programs
- State-specific implementation
- Regularly validated against administrative data

**Limitations:**
- Assumes full program take-up (many eligible families don't participate)
- Doesn't include all programs (housing, childcare)
- Doesn't model behavioral responses
- Simplified household structures
- Doesn't account for regional cost-of-living differences
- No asset tests or categorical eligibility rules

**Bottom line:** Results show the *statutory* EMTR, which may differ from the *effective* EMTR experienced by real families.

## Further Reading

### Academic Papers

- Hoynes, H. & Rothstein, J. (2016). "Tax Policy Toward Low-Income Families," NBER Working Paper 22080
- Nichols, A. & Rothstein, J. (2016). "The Earned Income Tax Credit," Economics of Means-Tested Transfer Programs, Vol. 1
- Ziliak, J. (2016). "Temporary Assistance for Needy Families," Economics of Means-Tested Transfer Programs, Vol. 1

### Policy Reports

- Congressional Budget Office (2015). "Effective Marginal Tax Rates for Low- and Moderate-Income Workers"
- ASPE (2023). "Marginal Tax Rate Series" - https://aspe.hhs.gov/topics/poverty-economic-mobility/marginal-tax-rate-series
- GAO (2012). "Multiple Employment and Training Programs Suggest Need for Improved Coordination"

### Tools and Data

- PolicyEngine web app: https://policyengine.org/us
- PolicyEngine API documentation: https://policyengine.github.io/policyengine-us/
- GitHub repository: https://github.com/PolicyEngine/policyengine-us

## Support

For technical issues:
1. Check the troubleshooting section above
2. Review error messages in terminal
3. Consult PolicyEngine documentation

For assignment questions:
- Office hours: [Check syllabus]
- Email: [Instructor email]

## License

This lab uses open-source components:
- PolicyEngine-US: AGPL-3.0
- Flask: BSD-3-Clause
- Chart.js: MIT License

Educational materials (worksheet, README) created for PPD 661 at USC.

## Acknowledgments

This lab was developed using PolicyEngine-US, an open-source project led by Max Ghenis and Nikhil Woodruff. PolicyEngine makes tax-benefit microsimulation accessible to researchers, policymakers, and educators.

---

**Last Updated:** February 2026
**Version:** 1.0
