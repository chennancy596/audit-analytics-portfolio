-- SQLite example with invented order data and amounts in integer cents.
CREATE TEMP TABLE order_headers (order_id TEXT, customer_id TEXT);
CREATE TEMP TABLE order_lines (
    line_id INTEGER PRIMARY KEY,
    order_id TEXT NOT NULL,
    amount_cents INTEGER NOT NULL
);

INSERT INTO order_headers VALUES
    ('O-101', 'C-11'),
    ('O-102', 'C-12'),
    ('O-102', 'C-13');

INSERT INTO order_lines VALUES
    (1, 'O-101', 300000),
    (2, 'O-102', 720000),
    (3, 'O-103', 605000);

WITH header_counts AS (
    SELECT order_id, COUNT(*) AS matches
    FROM order_headers
    GROUP BY order_id
),
classified_lines AS (
    SELECT l.amount_cents, COALESCE(h.matches, 0) AS matches
    FROM order_lines AS l
    LEFT JOIN header_counts AS h ON h.order_id = l.order_id
),
totals AS (
    SELECT
        SUM(amount_cents) AS source_cents,
        SUM(CASE WHEN matches > 1 THEN amount_cents * (matches - 1)
                 ELSE 0 END) AS duplicate_cents,
        SUM(CASE WHEN matches = 0 THEN amount_cents
                 ELSE 0 END) AS omitted_cents
    FROM classified_lines
),
inner_join_total AS (
    SELECT SUM(l.amount_cents) AS joined_cents
    FROM order_lines AS l
    INNER JOIN order_headers AS h ON h.order_id = l.order_id
)
SELECT
    source_cents,
    joined_cents,
    duplicate_cents,
    omitted_cents,
    duplicate_cents + omitted_cents AS absolute_error_cents,
    joined_cents - source_cents AS net_error_cents,
    joined_cents = source_cents + duplicate_cents - omitted_cents AS reconciles
FROM totals CROSS JOIN inner_join_total;
