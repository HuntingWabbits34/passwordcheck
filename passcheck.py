import re
import getpass
stored_passwords = []

def check_pw(pw):
    if len(pw) < 8:
        return False, "too short (min 8 chars)"
    if not re.search(r"[0-9]", pw):
        return False, "needs a number"
    if not re.search(r"[!@#$%^&*()_+\-=]", pw):
        return False, "needs a special character"
    if not re.search(r"[a-z]", pw):
        return False, "needs a lowercase letter"
    if not re.search(r"[A-Z]", pw):
        return False, "needs an uppercase letter"
    return True, "ok"

def score_pw(pw):
    score = 0
    if len(pw) >= 8: score += 1
    if len(pw) >= 12: score += 1
    if re.search(r"[0-9]", pw): score += 1
    if re.search(r"[!@#$%&*()]", pw): score += 1
    if re.search(r"[a-z]", pw) and re.search(r"[A-Z]", pw): score += 1
    return score

def label(score):
    if score <= 2: return "weak"
    if score <= 3: return "moderate"
    if score == 5: return "strong"


while True:
    pw = input("Enter a password to check it(or 'quit' to exit): ")
    
    if pw == "":
        print("bye")
        break

    valid, reason = check_pw(pw)
    s = score_pw(pw)

    if valid:
        stored_passwords.append(pw)
        print(f"Password accepted [{label(s)}] - score {s}/5")
        print(f"Total stored: {len(stored_passwords)}")
    else:
        print(f"Rejected: {reason}")

    print()