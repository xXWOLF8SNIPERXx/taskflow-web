import pytest
from task_service import add_task, count_tasks, remove_task, clear_tasks, search_tasks
@pytest.fixture
def sample_tasks():
    return ["Read chapter 1", "Solve lab", "Push to GitHub"]

# Normal cases
def test_count_empty_list():
    assert count_tasks([]) == 0

def test_count_single_task():
    assert count_tasks(["Read chapter 1"]) == 1

def test_count_three_tasks(sample_tasks):
    assert count_tasks(sample_tasks) == 3

# Parametrized normalization & edge cases
@pytest.mark.parametrize("raw_title, expected", [
    ("Read", "Read"),
    ("  Practice  ", "Practice"),
    ("Submit project", "Submit project"),
    ("\tReview code\n", "Review code"),
])
def test_add_task_normalizes_title(raw_title, expected):
    tasks = []
    add_task(tasks, raw_title)
    assert tasks == [expected]

# Exception cases
@pytest.mark.parametrize("invalid_title", ["", "   ", "\t\n"])
def test_add_task_rejects_blank_titles(invalid_title):
    tasks = []
    with pytest.raises(ValueError, match="cannot be empty"):
        add_task(tasks, invalid_title)

# Edge cases
def test_remove_existing_task(sample_tasks):
    assert remove_task(sample_tasks, "Solve lab") is True
    assert sample_tasks == ["Read chapter 1", "Push to GitHub"]

def test_remove_from_empty_list():
    assert remove_task([], "Read") is False

def test_clear_tasks(sample_tasks):
    assert clear_tasks(sample_tasks) == []

def test_remove_missing_task_returns_false(sample_tasks):
    result = remove_task(sample_tasks, "NonExistentTask")
    assert result is False
    assert len(sample_tasks) == 3

def test_search_tasks_case_insensitive(sample_tasks):
    assert search_tasks(sample_tasks, "lab") == ["Solve lab"]

def test_search_tasks_empty_keyword_returns_all(sample_tasks):
    assert search_tasks(sample_tasks, "   ") == sample_tasks    