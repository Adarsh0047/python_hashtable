import pytest

from hashtable import Hashtable, BLANK


def test_should_create_hash_table():
    assert Hashtable(capacity=100) is not None

def test_should_always_pass():
    assert 2 + 2 == 4, "This is a dummy test"

def test_should_report_capacity():
    assert len(Hashtable(capacity=100)) == 100

def test_should_create_empty_value_slots():
    
    # Given
    expected_values = [BLANK, BLANK, BLANK]
    hash_table = Hashtable(capacity=3)

    # When
    values = hash_table.values

    # Then
    assert values == expected_values

def test_should_insert_key_value_pairs():

    # Given
    hash_table = Hashtable(capacity=100)

    # When
    hash_table["hola"] = "hello"
    hash_table[37.5] = 32
    hash_table[False] = True

    # Then
    assert "hello" in hash_table.values
    assert 32 in hash_table.values
    assert True in hash_table.values

    assert len(hash_table) == 100

def test_should_not_contain_none_when_created():
    assert None not in Hashtable(capacity=100).values

@pytest.mark.skip
def test_should_not_decrease_in_length_when_delete():
    pass
