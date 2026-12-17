SELECT category,
       COUNT(*) AS total_books,
       AVG(price) AS average_price
FROM books
GROUP BY category
ORDER BY total_books DESC;

SELECT *
FROM (
    SELECT *,
    ROW_NUMBER() OVER(
        PARTITION BY rating
        ORDER BY price DESC
    ) AS rn
    FROM books
)
WHERE rn <= 5;

SELECT category, AVG(rating)
FROM books
GROUP BY category
HAVING AVG(rating) > (
    SELECT AVG(rating) FROM books
);
