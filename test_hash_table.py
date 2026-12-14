import pytest

from hashtable import Hashtable, BLANK


@pytest.fixture
def hash_table():
    sample_data = Hashtable(capacity=100)
    sample_data["hola"] = "Hello"
    sample_data[98.6] = 37
    sample_data[False] = True
    return sample_data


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

def test_should_retreive_values_using_key(hash_table):
    assert hash_table["hola"] == "Hello"
    assert hash_table[98.6] == 37
    assert hash_table[False] == True

def test_should_error_on_missing_key():
    hash_table = Hashtable(capacity=100)
    with pytest.raises(KeyError) as exception_info:
        hash_table["missing_key"]
    assert exception_info.value.args[0] == "missing_key"

def test_should_find_key(hash_table):
    assert "hola" in hash_table

def test_should_not_find_key(hash_table):
    assert "missing_key" not in hash_table

def test_should_get_value(hash_table):
    assert hash_table.get("hola") == "Hello"

def test_should_get_none_when_missing_value(hash_table):
    assert hash_table.get("missing_key") == None

def test_should_get_value_with_default(hash_table):
    assert hash_table.get("hola", "default") == "Hello"

def test_should_get_default_without_value(hash_table):
    assert hash_table.get("missing_key", "default") == "default"

def test_should_delete_key_value_pair(hash_table):
    assert "hola" in hash_table
    assert "hello" not in hash_table.values
    assert len(hash_table) == 100

    del hash_table["hola"]

    assert "hola" not in hash_table
    assert "Hello" not in hash_table.values

def test_should_raise_key_error_when_deleting(hash_table):
    with pytest.raises(KeyError) as exception_info:
        del hash_table["missing_key"]
    assert exception_info.value.args[0] == "missing_key"

def test_should_update_value(hash_table):
    assert hash_table["hola"] == "Hello"

    hash_table["hola"] = "hallo"

    assert hash_table["hola"] == "hallo"
    assert hash_table[98.6] == 37
    assert hash_table[False] is True
    assert len(hash_table) == 100