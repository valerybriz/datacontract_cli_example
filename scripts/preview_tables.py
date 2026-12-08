"""Preview rows from the Mexico City DuckDB database.

One function, preview_table(), reads whichever table you pass in:

    preview_table("parks")
    preview_table("ecobici", limit=5)
"""

import argparse
from pathlib import Path

import duckdb

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "cdmx.duckdb"
TABLES = ("parks", "ecobici")
MAX_COLUMN_WIDTH = 36


def preview_table(
    table: str,
    limit: int = 20,
    db_path: Path = DB_PATH,
) -> None:
    """Print a short preview of `parks` or `ecobici`.

    `table` selects the table. `limit` caps how many rows are shown.
    """
    if table not in TABLES:
        allowed = ", ".join(TABLES)
        raise ValueError(f"Unknown table {table!r}. Choose one of: {allowed}")
    if limit < 1:
        raise ValueError("limit must be at least 1")
    if not db_path.exists():
        raise FileNotFoundError(
            f"Database not found at {db_path}."
        )

    with duckdb.connect(str(db_path), read_only=True) as connection:
        total = connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        cursor = connection.execute(f"SELECT * FROM {table} ORDER BY id LIMIT ?", (limit,))
        columns = [column[0] for column in cursor.description]
        rows = cursor.fetchall()

    shown = [_format_row(row) for row in rows]
    widths = []
    for index, column in enumerate(columns):
        width = len(column)
        for row in shown:
            width = max(width, len(row[index]))
        widths.append(min(MAX_COLUMN_WIDTH, width))

    print(f"\n{table} ({total} rows, showing {len(rows)})")
    print(_format_line(columns, widths))
    print(_format_line(["-" * width for width in widths], widths))
    for row in shown:
        print(_format_line(row, widths))


def _format_row(row: tuple) -> list[str]:
    formatted = []
    for value in row:
        text = "" if value is None else str(value)
        if len(text) > MAX_COLUMN_WIDTH:
            text = text[: MAX_COLUMN_WIDTH - 1] + "…"
        formatted.append(text)
    return formatted


def _format_line(values: list[str], widths: list[int]) -> str:
    return "  ".join(value.ljust(width) for value, width in zip(values, widths))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Preview the parks or ecobici table in data/cdmx.duckdb."
    )
    parser.add_argument(
        "table",
        nargs="?",
        choices=TABLES,
        help="Table to preview. Omit it to preview both tables.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=20,
        help="Maximum number of rows to print (default: 20).",
    )
    args = parser.parse_args()

    tables = (args.table,) if args.table else TABLES
    for table in tables:
        preview_table(table, limit=args.limit)


if __name__ == "__main__":
    main()
