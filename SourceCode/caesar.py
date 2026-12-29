"""Core Caesar cipher and cryptanalysis logic (written by us, no crypto libraries)."""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# Typical letter frequencies (%) in English text, A to Z
ENGLISH_FREQ = [
    8.17, 1.49, 2.78, 4.25, 12.70, 2.23, 2.02, 6.09, 6.97, 0.15, 0.77, 4.03, 2.41,
    6.75, 7.51, 1.93, 0.10, 5.99, 6.33, 9.06, 2.76, 0.98, 2.36, 0.15, 1.97, 0.07,
]


def validate_text(text):
    """Return the text unchanged, or raise ValueError with a clear message."""
    if not text.strip():
        raise ValueError("Please enter a message first.")
    for ch in text:
        if ch.isalpha() and not ch.isascii():
            raise ValueError(f"Unsupported letter '{ch}'. Only English letters A-Z are allowed.")
    if not any(ch.isalpha() for ch in text):
        raise ValueError("The message must contain at least one English letter.")
    return text


def validate_key(key_text):
    """Convert the key typed by the user into an integer from 0 to 25."""
    key_text = str(key_text).strip()
    if not key_text:
        raise ValueError("Please enter a key (0 to 25).")
    if not (key_text.isascii() and key_text.isdigit()):
        raise ValueError("Key must be a whole number from 0 to 25.")
    key = int(key_text)
    if key > 25:
        raise ValueError("Key is out of range. Use a number from 0 to 25.")
    return key


def shift_char(ch, shift):
    """Shift one letter, keeping its case. Other characters are not changed."""
    if not (ch.isascii() and ch.isalpha()):
        return ch
    base = ord("A") if ch.isupper() else ord("a")
    # position 0..25 -> add the shift -> wrap around with mod 26
    return chr((ord(ch) - base + shift) % 26 + base)


def encrypt(text, key):
    """C = (P + K) mod 26"""
    return "".join(shift_char(ch, key) for ch in text)


def decrypt(text, key):
    """P = (C - K) mod 26"""
    return "".join(shift_char(ch, -key) for ch in text)


def steps(text, key, mode, limit=60):
    """Explain the calculation for the first `limit` letters."""
    sign = "+" if mode == "encrypt" else "-"
    lines = []
    letters = [ch for ch in text if ch.isalpha()]
    for ch in letters[:limit]:
        p = ALPHABET.index(ch.upper())
        r = (p + key) % 26 if mode == "encrypt" else (p - key) % 26
        lines.append(f"{ch.upper()} ({p:2}) : ({p:2} {sign} {key:2}) mod 26 = {r:2} -> {ALPHABET[r]}")
    if len(letters) > limit:
        lines.append(f"... {len(letters) - limit} more letters processed the same way")
    return lines


def letter_counts(text):
    """Count how many times each letter A-Z appears."""
    counts = [0] * 26
    for ch in text.upper():
        if ch in ALPHABET:
            counts[ALPHABET.index(ch)] += 1
    return counts


def letter_frequencies(text):
    """Letter frequencies as percentages."""
    counts = letter_counts(text)
    total = sum(counts)
    return [100 * c / total if total else 0.0 for c in counts]


def chi_squared(text):
    """Distance from normal English. A LOWER score means more like English."""
    counts = letter_counts(text)
    total = sum(counts)
    if total == 0:
        return float("inf")
    score = 0.0
    for observed, percent in zip(counts, ENGLISH_FREQ):
        expected = total * percent / 100
        score += (observed - expected) ** 2 / expected
    return score


def all_shifts(ciphertext):
    """Brute force: (key, candidate plaintext, score) for all 26 keys, in key order."""
    results = []
    for key in range(26):
        candidate = decrypt(ciphertext, key)
        results.append((key, candidate, chi_squared(candidate)))
    return results


def best_guess(ciphertext):
    """The candidate that looks most like English (may be wrong for short text)."""
    return min(all_shifts(ciphertext), key=lambda row: row[2])
