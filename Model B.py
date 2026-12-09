"""
Durability-Probability Model (Model B)
--------------------------------------
A second, probabilistic cost model that sits alongside the rule-based
calculator in damage_calculator.py.

Model A (damage_calculator.py) is deterministic:
    cost = base x brand x body x severity

Model B (this file) adds a failure probability for the specific
brand-part pair:
    cost = Model A cost x (1 + failure_probability)

Failure probabilities are ILLUSTRATIVE. and are not actual data taken from anywhere

"""

from damage_calculator import (
    BRANDS,
    BODY_TYPES,
    DAMAGE_COST,
    calculate_cost,
    show_menu,
    get_choice,
    ask_yes_no,
)

# ---------------------------------------------------------------
# 1. FAILURE PROBABILITY TABLE
# ---------------------------------------------------------------
# Probability that a given brand will require repair of a given part.
# Any pair not listed falls back to DEFAULT_PROBABILITY.

DEFAULT_PROBABILITY = 0.10

FAILURE_PROBABILITY = {
    "Toyota":        {"broken glass": 0.05, "broken lights": 0.07, "dents": 0.06,
                      "scratch": 0.04, "lost parts": 0.05, "torn": 0.05,
                      "punctured": 0.06},
    "Honda":         {"broken glass": 0.06, "broken lights": 0.08, "dents": 0.07,
                      "scratch": 0.05, "lost parts": 0.06, "torn": 0.06,
                      "punctured": 0.07},
    "Ford":          {"broken glass": 0.09, "broken lights": 0.10, "dents": 0.08,
                      "scratch": 0.07, "lost parts": 0.09, "torn": 0.08,
                      "punctured": 0.09},
    "Nissan":        {"broken glass": 0.10, "broken lights": 0.11, "dents": 0.09,
                      "scratch": 0.08, "lost parts": 0.10, "torn": 0.09,
                      "punctured": 0.10},
    "Hyundai":       {"broken glass": 0.07, "broken lights": 0.09, "dents": 0.07,
                      "scratch": 0.06, "lost parts": 0.07, "torn": 0.07,
                      "punctured": 0.08},
    "Volkswagen":    {"broken glass": 0.12, "broken lights": 0.14, "dents": 0.10,
                      "scratch": 0.09, "lost parts": 0.11, "torn": 0.10,
                      "punctured": 0.12},
    "Audi":          {"broken glass": 0.14, "broken lights": 0.17, "dents": 0.11,
                      "scratch": 0.10, "lost parts": 0.13, "torn": 0.12,
                      "punctured": 0.14},
    "BMW":           {"broken glass": 0.15, "broken lights": 0.20, "dents": 0.10,
                      "scratch": 0.09, "lost parts": 0.14, "torn": 0.12,
                      "punctured": 0.15},
    "Mercedes-Benz": {"broken glass": 0.12, "broken lights": 0.18, "dents": 0.08,
                      "scratch": 0.08, "lost parts": 0.12, "torn": 0.10,
                      "punctured": 0.13},
    "Tesla":         {"broken glass": 0.18, "broken lights": 0.22, "dents": 0.12,
                      "scratch": 0.11, "lost parts": 0.16, "torn": 0.14,
                      "punctured": 0.17},
}


def get_probability(brand, damage):
    #Return the failure probability for a brand-damage pair.
    if damage == "non-damaged":
        return 0.0
    return FAILURE_PROBABILITY.get(brand, {}).get(damage, DEFAULT_PROBABILITY)


def calculate_cost_probabilistic(brand, body, damage):
    #Return (severity, base_cost, probability, adjusted_cost).
    severity, base_cost = calculate_cost(brand, body, damage)
    p = get_probability(brand, damage)
    adjusted = round(base_cost * (1 + p), 2)
    return severity, base_cost, p, adjusted


# ---------------------------------------------------------------
# 2. COMPARISON REPORT
# ---------------------------------------------------------------

def print_comparison(brand, body, recorded):
    #Print Model A vs Model B for each recorded damage, plus totals.
    print("\n" + "=" * 72)
    print("        MODEL A (RULE-BASED)  vs  MODEL B (FAILURE-PROBABILITY)")
    print("=" * 72)
    print(f"  Brand: {brand}    Body type: {body}")
    print("-" * 72)
    print(f"  {'Damage':<14} {'Severity':<20} {'Model A':>9} {'p':>6} {'Model B':>9} {'Diff':>9}")
    print("-" * 72)

    total_a = 0.0
    total_b = 0.0
    for damage in recorded:
        severity, cost_a, p, cost_b = calculate_cost_probabilistic(brand, body, damage)
        total_a += cost_a
        total_b += cost_b
        diff = cost_b - cost_a
        print(f"  {damage:<14} {severity:<20} ${cost_a:>7,.2f} {p:>6.2f} ${cost_b:>7,.2f} {diff:>+8.2f}")

    print("-" * 72)
    print(f"  {'TOTAL':<14} {'':<20} ${total_a:>7,.2f} {'':>6} ${total_b:>7,.2f} {total_b - total_a:>+8.2f}")
    print("=" * 72)

    if total_a > 0:
        pct = (total_b - total_a) / total_a * 100
        print(f"  Model B is {pct:+.1f}% relative to Model A for this selection.")
    print("  Note: failure probabilities are illustrative, not real reliability data.")


# ---------------------------------------------------------------
# 3. MAIN PROGRAM
# ---------------------------------------------------------------

def main():
    print("=" * 72)
    print("     VEHICLE DAMAGE CALCULATOR - DURABILITY-PROBABILITY MODEL (B)")
    print("=" * 72)

    show_menu("Select a car brand:", BRANDS)
    brand = BRANDS[get_choice("Enter number (1-10): ", len(BRANDS)) - 1]

    show_menu("Select a body type:", BODY_TYPES)
    body = BODY_TYPES[get_choice("Enter number (1-5): ", len(BODY_TYPES)) - 1]

    damage_options = list(DAMAGE_COST.keys())
    recorded = []

    while True:
        show_menu("Select the damage type:", damage_options)
        damage = damage_options[get_choice("Enter number (1-8): ", len(damage_options)) - 1]
        recorded.append(damage)
        print(f"  Added: {damage}")

        if not ask_yes_no("Are there more damaged parts? (y/n): "):
            break

    print_comparison(brand, body, recorded)


if __name__ == "__main__":
    main()