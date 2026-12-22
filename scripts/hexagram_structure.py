"""King Wen sequence and structural trigram labels for hexagram editions."""

TRIGRAMS = {
    1: ("Sky", "Sky"), 2: ("earth", "earth"), 3: ("Water", "Thunder"),
    4: ("Mountain", "Water"), 5: ("Water", "Sky"), 6: ("Sky", "Water"),
    7: ("earth", "Water"), 8: ("Water", "earth"), 9: ("Wind", "Sky"),
    10: ("Sky", "Lake"), 11: ("earth", "Sky"), 12: ("Sky", "earth"),
    13: ("Sky", "Fire"), 14: ("Fire", "Sky"), 15: ("earth", "Mountain"),
    16: ("Thunder", "earth"), 17: ("Lake", "Thunder"), 18: ("Mountain", "Wind"),
    19: ("earth", "Lake"), 20: ("Wind", "earth"), 21: ("Fire", "Thunder"),
    22: ("Mountain", "Fire"), 23: ("Mountain", "earth"), 24: ("earth", "Thunder"),
    25: ("Sky", "Thunder"), 26: ("Mountain", "Sky"), 27: ("Mountain", "Thunder"),
    28: ("Lake", "Wind"), 29: ("Water", "Water"), 30: ("Fire", "Fire"),
    31: ("Lake", "Mountain"), 32: ("Thunder", "Wind"), 33: ("Sky", "Mountain"),
    34: ("Thunder", "Sky"), 35: ("Fire", "earth"), 36: ("earth", "Fire"),
    37: ("Wind", "Fire"), 38: ("Fire", "Lake"), 39: ("Water", "Mountain"),
    40: ("Thunder", "Water"), 41: ("Mountain", "Lake"), 42: ("Wind", "Thunder"),
    43: ("Lake", "Sky"), 44: ("Sky", "Wind"), 45: ("Lake", "earth"),
    46: ("earth", "Wind"), 47: ("Lake", "Water"), 48: ("Water", "Wind"),
    49: ("Lake", "Fire"), 50: ("Fire", "Wind"), 51: ("Thunder", "Thunder"),
    52: ("Mountain", "Mountain"), 53: ("Wind", "Mountain"), 54: ("Thunder", "Lake"),
    55: ("Thunder", "Fire"), 56: ("Fire", "Mountain"), 57: ("Wind", "Wind"),
    58: ("Lake", "Lake"), 59: ("Wind", "Water"), 60: ("Water", "Lake"),
    61: ("Wind", "Lake"), 62: ("Thunder", "Mountain"), 63: ("Water", "Fire"),
    64: ("Fire", "Water"),
}


def structural_title(number: int) -> str:
    top, bottom = TRIGRAMS[number]
    return f"#{number} ({top}/{bottom})"
