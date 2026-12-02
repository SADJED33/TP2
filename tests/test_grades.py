import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from grades import clean_grades, average, mention, max_grade


# ---- clean_grades ----
def test_clean_grades_keeps_valid():
    assert clean_grades([0, 10, 20, 15.5]) == [0, 10, 20, 15.5]


def test_clean_grades_removes_out_of_range():
    assert clean_grades([-1, 21, 12]) == [12]


def test_clean_grades_removes_non_numeric():
    assert clean_grades(["a", None, 8, "12"]) == [8]


# ---- average ----
def test_average_normal():
    assert average([10, 20]) == 15


def test_average_empty():
    assert average([]) is None


# ---- mention ----
def test_mention_none():
    assert mention(None) == "Aucune note"


def test_mention_insuffisant():
    assert mention(9.99) == "Insuffisant"


def test_mention_moyen():
    assert mention(10) == "Moyen"
    assert mention(13.99) == "Moyen"


def test_mention_bien():
    assert mention(14) == "Bien"
    assert mention(20) == "Bien"


# ---- max_grade ----
def test_max_grade_normal():
    assert max_grade([10, 15, 12]) == 15


def test_max_grade_single():
    assert max_grade([7]) == 7


def test_max_grade_empty():
    assert max_grade([]) is None
