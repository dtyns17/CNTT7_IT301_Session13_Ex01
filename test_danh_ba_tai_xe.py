from danh_ba_tai_xe import DriverTable


def test_index_uses_order_and_current_capacity():
    table = DriverTable(16)
    assert table._index("TX1001") == 4
    assert table._index("TX1010") == 2
    assert table._index("TX2100") == 3


def test_put_and_get_existing_driver():
    table = DriverTable(16)
    table.put("TX1001", "Nguyen Van A")
    assert table.get("TX1001") == "Nguyen Van A"


def test_get_missing_driver_returns_default():
    table = DriverTable(16)
    assert table.get("TX9999") is None
    assert table.get("TX9999", "không có") == "không có"


def test_put_updates_existing_name_without_increasing_size():
    table = DriverTable(16)
    table.put("TX1001", "Nguyen Van A")
    table.put("TX1001", "Nguyen Van B")
    assert table.get("TX1001") == "Nguyen Van B"
    assert table._size == 1


def test_bucket_statistics():
    table = DriverTable(16)
    codes = ["TX1001", "TX1002", "TX1003", "TX1004", "TX1005", "TX1006",
             "TX1010", "TX1100", "TX2001", "TX1020", "TX1200", "TX2100"]
    for number, code in enumerate(codes, 1):
        table.put(code, f"Tai xe {number}")
    assert table.used_buckets() == 9
    assert table.longest_bucket() == 2
