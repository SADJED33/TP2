def clean_grades(values):
    """Keep only numeric values between 0 and 20."""
    return [
        v for v in values
        if isinstance(v, (int, float)) and not isinstance(v, bool) and 0 <= v <= 20
    ]


def average(values):
    """Return the mean, or None if the list is empty."""
    if not values:
        return None
    return sum(values) / len(values)


def mention(avg):
    """Return the mention for an average."""
    if avg is None:
        return "Aucune note"
    if avg < 10:
        return "Insuffisant"
    if avg < 14:
        return "Moyen"
    return "Bien"



def max_grade(values):
    """Retourne la plus grande note ou None."""
    if not values:
        return None
    return max(values)
