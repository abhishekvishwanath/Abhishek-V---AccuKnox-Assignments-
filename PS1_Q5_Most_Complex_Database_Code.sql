-- Anime ratings database: tables, sample data, joins and functions

CREATE TABLE users (
    user_id   INTEGER PRIMARY KEY,
    username  VARCHAR(50) NOT NULL,
    country   VARCHAR(50)
);

CREATE TABLE anime (
    anime_id  INTEGER PRIMARY KEY,
    name      VARCHAR(100) NOT NULL,
    genre     VARCHAR(50),
    episodes  INTEGER
);

CREATE TABLE ratings (
    user_id   INTEGER REFERENCES users(user_id),
    anime_id  INTEGER REFERENCES anime(anime_id),
    rating    INTEGER CHECK (rating BETWEEN 1 AND 10),
    PRIMARY KEY (user_id, anime_id)
);

INSERT INTO users VALUES
    (1, 'abhi', 'India'), (2, 'meera', 'India'),
    (3, 'kenji', 'Japan'), (4, 'sara', 'USA'),
    (5, 'riya', NULL);

INSERT INTO anime VALUES
    (101, 'Death Note', 'Thriller', 37),
    (102, 'Naruto', 'Action', 220),
    (103, 'Your Name', 'Romance', 1),
    (104, 'Attack on Titan', 'Action', 87);

INSERT INTO ratings VALUES
    (1, 101, 9), (1, 102, 7), (2, 101, 10), (2, 103, 8),
    (3, 102, 6), (3, 104, 9), (4, 104, 10), (4, 101, 8);

-- 1. INNER JOIN: who rated what
SELECT u.username, a.name, r.rating
FROM ratings r
JOIN users u ON u.user_id = r.user_id
JOIN anime a ON a.anime_id = r.anime_id
ORDER BY u.username;

-- 2. Aggregate functions: average, highest and number of ratings per anime
SELECT a.name,
       ROUND(AVG(r.rating), 2) AS avg_rating,
       MAX(r.rating)           AS top_rating,
       COUNT(r.rating)         AS total_ratings
FROM anime a
LEFT JOIN ratings r ON r.anime_id = a.anime_id
GROUP BY a.name
ORDER BY avg_rating DESC;

-- 3. GROUP BY + HAVING: genres with an average rating above 8
SELECT a.genre, ROUND(AVG(r.rating), 2) AS avg_rating
FROM anime a
JOIN ratings r ON r.anime_id = a.anime_id
GROUP BY a.genre
HAVING AVG(r.rating) > 8;

-- 4. String functions + COALESCE: every user, even those with no ratings
SELECT UPPER(u.username)              AS username,
       COALESCE(u.country, 'Unknown') AS country,
       COUNT(r.anime_id)              AS anime_rated
FROM users u
LEFT JOIN ratings r ON r.user_id = u.user_id
GROUP BY u.username, u.country;

-- 5. Subquery: anime rated above the overall average
SELECT a.name, r.rating
FROM ratings r
JOIN anime a ON a.anime_id = r.anime_id
WHERE r.rating > (SELECT AVG(rating) FROM ratings);

-- 6. CASE: label each rating
SELECT u.username, a.name, r.rating,
       CASE WHEN r.rating >= 9 THEN 'Excellent'
            WHEN r.rating >= 7 THEN 'Good'
            ELSE 'Average' END AS verdict
FROM ratings r
JOIN users u ON u.user_id = r.user_id
JOIN anime a ON a.anime_id = r.anime_id;
