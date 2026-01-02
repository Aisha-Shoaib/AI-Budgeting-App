import tkinter as tk
from tkinter import messagebox, ttk

class BudgetApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Budget Tracker")
        self.root.geometry("480x600")
        self.root.config(bg="#f7f7f7")

        # store expenses here
        self.expenses = {}

        tk.Label(root, text="Monthly Budget App", font=("Arial", 16, "bold"), bg="#f7f7f7").pack(pady=10)

        # income input
        tk.Label(root, text="Enter your income:", font=("Arial", 12), bg="#f7f7f7").pack()
        self.income_input = tk.Entry(root, width=25, font=("Arial", 12))
        self.income_input.pack(pady=5)

        # expense category input
        tk.Label(root, text="Expense category:", font=("Arial", 12), bg="#f7f7f7").pack()
        self.cat_input = tk.Entry(root, width=25, font=("Arial", 12))
        self.cat_input.pack()

        tk.Label(root, text="Amount:", font=("Arial", 12), bg="#f7f7f7").pack()
        self.amt_input = tk.Entry(root, width=25, font=("Arial", 12))
        self.amt_input.pack(pady=5)

        # add expense button
        tk.Button(root, text="Add Expense", command=self.add_expense,
                  font=("Arial", 12, "bold"), bg="#4CAF50", fg="white").pack(pady=10)

        # treeview to show expenses
        self.tree = ttk.Treeview(root, columns=("Category", "Amount"), show='headings')
        self.tree.heading("Category", text="Category")
        self.tree.heading("Amount", text="Amount")
        self.tree.pack(pady=15, fill="x")

        # analyze button
        tk.Button(root, text="Analyze Budget", command=self.analyze,
                  font=("Arial", 12, "bold"), bg="#2196F3", fg="white").pack(pady=15)

    def add_expense(self):
        cat = self.cat_input.get().strip()
        amt = self.amt_input.get().strip()

        if not cat or not amt:
            messagebox.showerror("Error", "Category and amount needed!")
            return

        try:
            amt = float(amt)
        except:
            messagebox.showerror("Error", "Amount should be a number!")
            return

        # save it in dict and add to treeview
        self.expenses[cat] = amt
        self.tree.insert("", "end", values=(cat, amt))

        # clear entries
        self.cat_input.delete(0, tk.END)
        self.amt_input.delete(0, tk.END)

    def analyze(self):
        income_text = self.income_input.get().strip()
        if not income_text:
            messagebox.showerror("Error", "Please enter your income!")
            return

        try:
            income = float(income_text)
        except:
            messagebox.showerror("Error", "Income must be a number!")
            return

        if not self.expenses:
            messagebox.showerror("Error", "Add at least one expense first.")
            return

        total_exp = sum(self.expenses.values())
        savings = income - total_exp

        # simple 50/30/20 rule
        ideal_needs = income * 0.5
        ideal_wants = income * 0.3
        ideal_savings = income * 0.2

        # keywords for classification
        needs_words = ["rent", "food", "grocery", "bills", "transport", "utilities"]
        wants_words = ["shopping", "fun", "entertainment", "clothes", "movies"]

        needs, wants = 0, 0
        for k, v in self.expenses.items():
            k_lower = k.lower()
            if any(word in k_lower for word in needs_words):
                needs += v
            elif any(word in k_lower for word in wants_words):
                wants += v
            # else we just ignore misc categories

        overspent = []
        tips = []

        if needs > ideal_needs:
            overspent.append("Needs")
            tips.append("Try cutting down on bills or groceries.")

        if wants > ideal_wants:
            overspent.append("Wants")
            tips.append("Reduce entertainment or shopping expenses.")

        if savings < ideal_savings:
            overspent.append("Savings")
            tips.append("Try saving more, even a little helps!")

        summary = f"""
Total Income: {income}
Total Expenses: {total_exp}
Savings: {savings}

Overspent in: {', '.join(overspent) if overspent else 'None! 🎉'}

Tips:
- {'\n- '.join(tips) if tips else 'Looks good, keep it up!'}
"""
        messagebox.showinfo("Budget Analysis", summary)


root = tk.Tk()
app = BudgetApp(root)
root.mainloop()
