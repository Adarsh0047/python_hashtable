import pytest

from hashtable import Hashtable


@pytest.fixture
def hash_table():
    table = Hashtable(capacity=100)
    table["hola"] = "Hello"
    return table


@pytest.mark.parametrize("key, value", [
    ("hola", "Hello"),
    (98.6, 37),
    (False, True),
    (None, None),
    (-12, 0),
    (("a", "b"), []),
])
def test_should_store_pair_in_hashed_slot(key, value):
    table = Hashtable(7)
    table[key] = value
    expected = [None] * 7
    expected[hash(key) % 7] = (key, value)
    assert table.pairs == expected
    assert len(table) == 7
    assert key in table


def test_should_insert_multiple_pairs():
    table = Hashtable(100)
    table[98.6] = 37
    table[False] = True
    assert (98.6, 37) in table.pairs
    assert (False, True) in table.pairs


def test_should_retrieve_value_using_key(hash_table):
    assert hash_table["hola"] == "Hello"


def test_should_update_value_without_affecting_other_keys():
    table = Hashtable(3)
    table[0] = "Hello"
    table[1] = 37
    table[0] = "hallo"
    assert table.pairs == [(0, "hallo"), (1, 37), None]
    assert len(table) == 3


def test_should_error_on_missing_key():
    table = Hashtable(3)
    with pytest.raises(KeyError) as error:
        table["missing"]
    assert error.value.args == ("missing",)


def test_should_get_value(hash_table):
    assert hash_table.get("hola") == "Hello"


@pytest.mark.parametrize("value", ["Hello", None, False, 0, ""])
def test_should_get_stored_value_even_with_default(value):
    table = Hashtable(1)
    table["key"] = value
    assert table.get("key", "default") == value


def test_should_get_none_when_missing_key():
    assert Hashtable(1).get("missing") is None


def test_should_get_supplied_default_without_inserting_key():
    table = Hashtable(1)
    default = []
    assert table.get("missing", default) is default
    assert "missing" not in table


def test_should_clear_only_deleted_slot_and_keep_capacity():
    table = Hashtable(3)
    table[0] = "Hello"
    table[1] = "world"
    del table[0]
    assert len(table) == 3
    assert table.pairs == [None, (1, "world"), None]


def test_should_remove_deleted_key_from_membership(hash_table):
    del hash_table["hola"]
    assert "hola" not in hash_table


def test_should_raise_on_lookup_after_deletion(hash_table):
    del hash_table["hola"]
    with pytest.raises(KeyError):
        hash_table["hola"]


def test_should_return_default_after_deletion(hash_table):
    del hash_table["hola"]
    assert hash_table.get("hola", "missing") == "missing"


def test_should_raise_when_deleting_missing_key():
    table = Hashtable(2)
    table[0] = "keep"
    with pytest.raises(KeyError) as error:
        del table[1]
    assert error.value.args == (1,)
    assert table.pairs == [(0, "keep"), None]


def test_should_raise_when_deleting_twice(hash_table):
    del hash_table["hola"]
    with pytest.raises(KeyError):
        del hash_table["hola"]


def test_should_allow_deleting_stored_none():
    table = Hashtable(1)
    table["key"] = None
    del table["key"]
    assert "key" not in table


def test_should_reuse_deleted_slot(hash_table):
    del hash_table["hola"]
    hash_table["hola"] = "again"
    assert ("hola", "again") in hash_table.pairs
    assert "hola" in hash_table


def test_items_behaves_like_dict_items():
    table = Hashtable(5)
    expected = {3: "three", 1: None}
    for key, value in expected.items():
        table[key] = value

    items = table.items()
    assert set(items) == expected.items()
