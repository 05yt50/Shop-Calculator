# 🛒 Shop Calculator CLI — Smart Checkout Practice (Python)

> ⚡ **Résumé:** Beginner CLI script built during my Python fundamentals practice in VS Code. It asks for the number of items, records each item name and price using loops and lists, supports case-insensitive confirmation (`.lower()`), and prints the items list and total cost.

## ✨ What It Does
- 🔢 Asks how many items you want to buy (`int`)
- 📝 Collects each item name and price (`float`) inside a `for` loop
- ✅ Supports case-insensitive confirmation (`yes` / `YES`) via `.lower()`
- 💰 Prints the items list and total sum (`sum(prices)`)

## 🚀 Run It
```bash
python test.py
🛠️ Next Upgrades
• 🛡️ Wrap int() and float() inputs in try/except to prevent ValueError
• ⌨️ Use input() instead of print() if you truly want to pause on exit
• 🧩 Refactor checkout logic into reusable functions
