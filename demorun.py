import tkinter as tk
from tkinter import messagebox
import os

def suggest_investment():
    # ... (rest of your suggest_investment function remains the same)
    try:
        earnings = float(earnings_entry.get())
        debts = float(debts_entry.get())
        savings = float(savings_entry.get())
        investment_capability = float(investment_entry.get())
        risk_preference = risk_var.get()

        if not risk_preference:
            messagebox.showwarning("Input Error", "Please select your risk preference")
            return

        if investment_capability <= 0:
            messagebox.showerror("Warning", "Your investment capability is zero or negative. Consider increasing it.")
            return

        # Investment suggestions based on risk preference
        recommendations = {
            "Safe Investment": (
                "1. Fixed Deposits (FDs)\n"
                "2. Government Bonds\n"
                "3. High-Interest Savings Accounts\n"
                "4. Public Provident Fund (PPF)\n"
                "5. Gold (Physical or Digital)"
            ),
            "Intermediate Risk": (
                "1. Index Funds & ETFs\n"
                "2. Blue-Chip Stocks\n"
                "3. Real Estate (Rental Properties)\n"
                "4. Balanced Mutual Funds\n"
                "5. REITs (Real Estate Investment Trusts)"
            ),
            "High Risk": (
                "1. Cryptocurrency (Bitcoin, Ethereum, etc.)\n"
                "2. Tech Startups & Venture Capital\n"
                "3. Forex Trading\n"
                "4. Small-Cap & Mid-Cap Stocks\n"
                "5. High-Leverage Stock Trading"
            ),
        }

        # Show recommendations
        messagebox.showinfo("Investment Advice", f"Based on your input:\n\n"
                                                 f"Earnings: {earnings}\n"
                                                 f"Debts: {debts}\n"
                                                 f"Savings: {savings}\n"
                                                 f"Investment Capability: {investment_capability}\n\n"
                                                 f"Recommended Investments for {risk_preference}:\n\n"
                                                 f"{recommendations[risk_preference]}")
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric values.")

# Create the main window
root = tk.Tk()
root.title("AI Investment Advisor")
root.geometry("400x400")

# Labels and Entry Fields
tk.Label(root, text="Earnings (₹):").grid(row=0, column=0, padx=10, pady=5)
earnings_entry = tk.Entry(root)
earnings_entry.grid(row=0, column=1, padx=10, pady=5)

tk.Label(root, text="Loans/Debts (₹):").grid(row=1, column=0, padx=10, pady=5)
debts_entry = tk.Entry(root)
debts_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(root, text="Savings (₹):").grid(row=2, column=0, padx=10, pady=5)
savings_entry = tk.Entry(root)
savings_entry.grid(row=2, column=1, padx=10, pady=5)

tk.Label(root, text="Investment Capability (₹):").grid(row=3, column=0, padx=10, pady=5)
investment_entry = tk.Entry(root)
investment_entry.grid(row=3, column=1, padx=10, pady=5)

# Risk preference selection
tk.Label(root, text="Select Your Risk Preference:").grid(row=4, column=0, padx=10, pady=5)
risk_var = tk.StringVar()
tk.Radiobutton(root, text="Safe Investment", variable=risk_var, value="Safe Investment").grid(row=5, column=0, columnspan=2)
tk.Radiobutton(root, text="Intermediate Risk", variable=risk_var, value="Intermediate Risk").grid(row=6, column=0, columnspan=2)
tk.Radiobutton(root, text="High Risk", variable=risk_var, value="High Risk").grid(row=7, column=0, columnspan=2)

# Submit Button
submit_button = tk.Button(root, text="Get Investment Advice", command=suggest_investment)
submit_button.grid(row=8, column=0, columnspan=2, pady=20)

root.mainloop()


