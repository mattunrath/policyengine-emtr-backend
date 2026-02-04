# Quick Start Guide

## 5-Minute Setup

### 1. Install Dependencies (One-time)

```bash
cd policyenginelab
pip3 install -r requirements.txt
```

Wait for installation to complete (~2-3 minutes).

### 2. Start the Backend

```bash
python3 backend.py
```

You should see:
```
Starting PolicyEngine EMTR Explorer backend...
Backend will be available at http://localhost:5001
 * Running on http://127.0.0.1:5001
```

**Keep this terminal window open!**

### 3. Open the App

- Double-click `index.html` to open in your browser
- Or drag `index.html` to your browser window

The app will automatically calculate for California with 2 children.

## Using the Tool

### Basic Workflow

1. **Select parameters:**
   - State (dropdown)
   - Number of children (0-4)
   - Maximum income to analyze

2. **Click "Calculate"**
   - Wait 10-30 seconds for calculations
   - Three charts will appear showing:
     - Net income vs employment income
     - Effective marginal tax rate (EMTR)
     - Benefit amounts by program

3. **Analyze results:**
   - Look for red regions in EMTR chart (benefit cliffs)
   - See which programs create high EMTRs
   - Export data as CSV for further analysis

### What to Look For

**Benefit Cliffs (EMTR > 50%):**
- Income ranges where earning more actually leaves you worse off
- Typically occur around $25,000-$45,000 for families with children
- Created by combination of EITC phase-out + SNAP reduction

**Program Interactions:**
- EITC: Negative EMTR (phase-in) then high positive (phase-out)
- SNAP: Gradual phase-out creates ~24% implicit tax
- CTC: Phases in, creating negative EMTR for low earners

## Common Issues

### "Failed to calculate" error
→ Make sure backend is running (`python3 backend.py`)

### Calculations taking too long
→ Reduce maximum income to $50,000

### Charts not showing
→ Use Chrome, Firefox, or Safari (not Internet Explorer)

## Next Steps

1. Complete Exercise 1 in the worksheet (California, 2 children)
2. Compare different numbers of children
3. Compare states (CA vs TX vs another)
4. Export your data for the reflection questions

## Questions?

See full README.md for:
- Detailed troubleshooting
- Technical documentation
- Understanding the methodology
- Further reading

---

**Ready to start?** Run `python3 backend.py` and open `index.html`!
