"""
DAY 01: PYTHON ESSENTIALS CRASH DRILL
====================================
Designed for developers transitioning from JavaScript / TypeScript & Zoho Deluge.
Run this file directly with: py day01_python_basics.py
"""

from collections import Counter, defaultdict

def header(title: str):
    print("\n" + "=" * 50)
    print(f"🔹 {title}")
    print("=" * 50)


# -------------------------------------------------------------
# 1. STRINGS & F-STRINGS (Template literals in JS: `Hello ${name}`)
# -------------------------------------------------------------
header("1. Strings & Slicing")
name = "Antigravity Engineer"
salary_target_lpa = 35

# In JS: `Target: ${salary_target_lpa} LPA`
# In Python: f-strings (put an 'f' before the quotes)
intro = f"Candidate: {name} | Target: ₹{salary_target_lpa}+ LPA"
print("F-String:", intro)

# Slicing: [start : stop : step]
text = "PYTHON"
print("First 3 chars [0:3]:", text[:3])      # 'PYT'
print("Last 2 chars [-2:]:", text[-2:])      # 'ON'
print("Reversed string [::-1]:", text[::-1]) # 'NOHTYP'


# -------------------------------------------------------------
# 2. LISTS (Dynamic Arrays - JS Array)
# -------------------------------------------------------------
header("2. Lists (Arrays)")
skills = ["Zoho Deluge", "TypeScript", "Node.js"]

# Adding & Removing
skills.append("Python")      # JS: skills.push("Python")
last_skill = skills.pop()    # JS: skills.pop()
skills.insert(0, "FastAPI")  # JS: skills.unshift("FastAPI")

print("Current Skills List:", skills)
print("Is 'Python' in list?:", "Python" in skills)  # O(n) search


# -------------------------------------------------------------
# 3. DICTIONARIES & SETS (Hash Maps & Hash Sets)
# -------------------------------------------------------------
header("3. Dictionaries (Hash Maps) & Sets")

# DICTIONARIES (JS Objects / Maps)
profile = {
    "role": "Applied AI Engineer",
    "location": "Chennai",
    "remote_only": True,
    "experience_years": 3
}

# Safe lookup with .get() (Avoids KeyError if key is missing)
currency = profile.get("currency", "USD")  # Returns default "USD" if not found
print(f"Role: {profile['role']} | Currency: {currency}")

# Iterating keys and values
for key, value in profile.items():
    print(f"  • {key}: {value}")

# SETS (Unique elements, O(1) instantaneous lookup)
# In JS: new Set([1, 2, 2, 3])
tags = {"remote", "full-time", "contract", "remote"} # Duplicates auto-removed
print("Unique Tags Set:", tags)
print("Is 'remote' present?:", "remote" in tags)     # O(1) time complexity!


# -------------------------------------------------------------
# 4. PYTHON SUPERPOWER: COMPREHENSIONS
# -------------------------------------------------------------
header("4. List & Dict Comprehensions")

# In JS: numbers.map(x => x * 2).filter(x => x > 4)
numbers = [1, 2, 3, 4, 5, 6]

# In Python: [expression for item in iterable if condition]
doubled_evens = [x * 2 for x in numbers if x % 2 == 0]
print("Doubled Even Numbers:", doubled_evens)

# Quick frequency count with collections.Counter (Huge for LeetCode!)
languages = ["python", "javascript", "python", "typescript", "python"]
frequency = Counter(languages)
print("Language Frequencies:", frequency)
print("Most common 1:", frequency.most_common(1))


# -------------------------------------------------------------
# 5. FUNCTIONS & TYPE HINTS
# -------------------------------------------------------------
header("5. Functions & Type Annotations")

def calculate_hourly_rate(annual_inr_lpa: float, inr_to_usd: float = 87.0) -> float:
    """Calculates approximate hourly rate for a remote contractor."""
    total_inr = annual_inr_lpa * 100_000
    total_usd = total_inr / inr_to_usd
    hourly_rate = total_usd / (50 * 40) # 50 weeks, 40 hrs/wk
    return round(hourly_rate, 2)

rate_for_35lpa = calculate_hourly_rate(35.0)
print(f"₹35 LPA translates to approximately: ${rate_for_35lpa}/hour")

print("\n" + "=" * 50)
print("✅ DAY 1 PYTHON ESSENTIALS EXECUTED SUCCESSFULLY!")
print("=" * 50)

