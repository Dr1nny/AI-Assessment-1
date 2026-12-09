"""
Vehicle Damage Calculator
-------------------------
A menu-driven terminal program that estimates repair cost from:
  brand -> body type -> one or more damage types -> severity -> cost.

Costs are illustrative placeholders.

"""

# ---------------------------------------------------------------
# 1. DATA TABLES
# ---------------------------------------------------------------

BRANDS = [
    "Toyota", "Honda", "Ford", "BMW", "Mercedes-Benz",
    "Audi", "Nissan", "Hyundai", "Volkswagen", "Tesla",
]

BRAND_MULTIPLIER = {
    "Toyota": 1.00, "Honda": 1.00, "Ford": 1.00,
    "Nissan": 1.00, "Hyundai": 0.95, "Volkswagen": 1.10,
    "Audi": 1.35, "BMW": 1.40, "Mercedes-Benz": 1.45,
    "Tesla": 1.60,
}

BODY_TYPES = ["Sedan", "SUV", "Crossover", "Pickup Truck", "Hatchback"]

BODY_MULTIPLIER = {
    "Sedan": 1.00, "SUV": 1.20, "Crossover": 1.10,
    "Pickup Truck": 1.25, "Hatchback": 0.90,
}

DAMAGE_COST = {
    "broken glass": 250,
    "broken lights": 180,
    "scratch": 120,
    "lost parts": 300,
    "dents": 200,
    "torn": 220,
    "punctured": 260,
    "non-damaged": 0,
}

SEVERITY = {
    "broken glass": "severely damaged",
    "broken lights": "moderately damaged",
    "scratch": "barely damaged",
    "lost parts": "severely damaged",
    "dents": "moderately damaged",
    "torn": "moderately damaged",
    "punctured": "severely damaged",
    "non-damaged": "non-damaged",
}

SEVERITY_MULTIPLIER = {
    "barely damaged": 1.00,
    "moderately damaged": 1.30,
    "severely damaged": 1.75,
    "non-damaged": 1.00,
}


# ---------------------------------------------------------------
# 2. HELPER FUNCTIONS
# ---------------------------------------------------------------

def show_menu(title, options):
    """Print a numbered menu and return the list of options."""
    print(f"\n{title}")
    print("-" * len(title))
    for i, option in enumerate(options, start=1):
        print(f"  {i}. {option}")
    return options


def get_choice(prompt, max_number):
    """Ask until the user enters a valid integer in 1..max_number."""
    while True:
        raw = input(prompt).strip()
        if not raw.isdigit():
            print("  Please enter a number.")
            continue
        n = int(raw)
        if 1 <= n <= max_number:
            return n
        print(f"  Please enter a number between 1 and {max_number}.")


def ask_yes_no(prompt):
    """Return True for yes, False for no."""
    while True:
        raw = input(prompt).strip().lower()
        if raw in ("y", "yes"):
            return True
        if raw in ("n", "no"):
            return False
        print("  Please enter 'y' or 'n'.")


def calculate_cost(brand, body, damage):
    """Return (severity, cost) for a single damage entry."""
    severity = SEVERITY[damage]
    base = DAMAGE_COST[damage]
    cost = base * BRAND_MULTIPLIER[brand] * BODY_MULTIPLIER[body] * SEVERITY_MULTIPLIER[severity]
    return severity, round(cost, 2)


# ---------------------------------------------------------------
# 3. MAIN PROGRAM
# ---------------------------------------------------------------

def main():
    print("=" * 46)
    print("          VEHICLE DAMAGE CALCULATOR")
    print("=" * 46)

    # Step 1: brand
    show_menu("Select a car brand:", BRANDS)
    brand = BRANDS[get_choice("Enter number (1-10): ", len(BRANDS)) - 1]

    # Step 2: body type
    show_menu("Select a body type:", BODY_TYPES)
    body = BODY_TYPES[get_choice("Enter number (1-5): ", len(BODY_TYPES)) - 1]

    # Step 3: one or more damaged parts
    damage_options = list(DAMAGE_COST.keys())
    recorded = []  # list of (damage, severity, cost)

    while True:
        show_menu("Select the damage type:", damage_options)
        damage = damage_options[get_choice("Enter number (1-8): ", len(damage_options)) - 1]
        severity, cost = calculate_cost(brand, body, damage)
        recorded.append((damage, severity, cost))
        print(f"  Added: {damage} ({severity}) - ${cost:,.2f}")

        if not ask_yes_no("Are there more damaged parts? (y/n): "):
            break

    # Step 4: report
    print("\n" + "=" * 46)
    print("                 REPORT")
    print("=" * 46)
    print(f"  Brand      : {brand}")
    print(f"  Body type  : {body}")
    print(f"  Damage(s)  : {len(recorded)} part(s)")
    print("-" * 46)
    for damage, severity, cost in recorded:
        print(f"    - {damage:<14} {severity:<20} ${cost:,.2f}")
    print("-" * 46)
    total = round(sum(c for _, _, c in recorded), 2)
    print(f"  TOTAL COST : ${total:,.2f}")
    print("=" * 46)

    if all(d == "non-damaged" for d, _, _ in recorded):
        print("  No repair needed. Total is $0.00.")


if __name__ == "__main__":
    main()