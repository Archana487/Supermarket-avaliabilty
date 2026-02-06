DROP TABLE IF EXISTS item_updates;

CREATE TABLE item_updates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    store_name TEXT NOT NULL,
    item_name TEXT NOT NULL,
    available INTEGER NOT NULL DEFAULT 0,
    updated_at TEXT NOT NULL
);
