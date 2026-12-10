import sqlite3
import menu


def make_db(path):
    connection = sqlite3.connect(path)
    cursor = connection.cursor()

    cursor.execute("PRAGMA foreign_keys = ON;")

    cursor.execute("""
                CREATE TABLE IF NOT EXISTS suppliers(
                supplier_ID INTEGER PRIMARY KEY,
                supplier_name TEXT NOT NULL,
                supplier_phone TEXT
                );
                """)

    cursor.execute("""
                CREATE TABLE IF NOT EXISTS parts(
                part_ID INTEGER PRIMARY KEY,
                part_name TEXT NOT NULL,
                quantity INTEGER CHECK(quantity >= 0),
                supplier_ID INTEGER NOT NULL,
                FOREIGN KEY (supplier_ID) REFERENCES suppliers(supplier_ID)
                );
                """)

    cursor.execute(
        "INSERT INTO suppliers (supplier_name, supplier_phone) VALUES (?, ?)",
        ("MIDE", "0909958877")
    )

    connection.commit()
    connection.close()


def read_parts(path):
    connection = sqlite3.connect(path)
    cursor = connection.cursor()
    cursor.execute("SELECT part_name, quantity, supplier_ID FROM parts")
    rows = cursor.fetchall()
    connection.close()
    return rows


def test_add_part(tmp_path, monkeypatch):
    test_db = tmp_path / "test.db"
    make_db(test_db)
    monkeypatch.setattr(menu, "DB_NAME", str(test_db))

    menu.add_part("resistor", 10, 1)

    assert read_parts(test_db) == [("resistor", 10, 1)]


def test_update_quantity(tmp_path, monkeypatch):
    test_db = tmp_path / "test.db"
    make_db(test_db)
    monkeypatch.setattr(menu, "DB_NAME", str(test_db))

    menu.add_part("resistor", 25, 1)
    menu.update_quantity(1, 40)

    assert read_parts(test_db) == [("resistor", 40, 1)]