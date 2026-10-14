-- Insert sample data for development and testing

-- Insert sample user (password is 'password123' hashed with bcrypt)
INSERT INTO users (username, email, hashed_password, full_name) VALUES 
('demo_user', 'demo@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewFmc6UCYoxOEnx6', 'Demo User'),
('john_doe', 'john@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewFmc6UCYoxOEnx6', 'John Doe')
ON CONFLICT (username) DO NOTHING;

-- Insert sample media (some popular movies and TV shows)
INSERT INTO media (tmdb_id, media_type, title, original_title, overview, release_date, vote_average, vote_count, runtime, status) VALUES 
(550, 'movie', 'Fight Club', 'Fight Club', 'A ticking-time-bomb insomniac and a slippery soap salesman channel primal male aggression into a shocking new form of therapy.', '1999-10-15', 85, 22878, 139, 'released'),
(238, 'movie', 'The Godfather', 'The Godfather', 'Spanning the years 1945 to 1955, a chronicle of the fictional Italian-American Corleone crime family.', '1972-03-14', 87, 17002, 175, 'released'),
(1399, 'tv', 'Game of Thrones', 'Game of Thrones', 'Seven noble families fight for control of the mythical land of Westeros.', '2011-04-17', 82, 11504, 60, 'ended'),
(1396, 'tv', 'Breaking Bad', 'Breaking Bad', 'A high school chemistry teacher diagnosed with inoperable lung cancer turns to manufacturing and selling methamphetamine.', '2008-01-20', 88, 8914, 47, 'ended')
ON CONFLICT (tmdb_id) DO NOTHING;

-- Insert sample ratings
INSERT INTO user_ratings (user_id, media_id, rating) VALUES 
(1, 1, 9.5),
(1, 2, 10.0),
(1, 3, 8.0),
(2, 1, 8.5),
(2, 4, 9.0)
ON CONFLICT (user_id, media_id) DO NOTHING;

-- Insert sample annotations
INSERT INTO user_annotations (user_id, media_id, title, content, is_public) VALUES 
(1, 1, 'Capolavoro cinematografico', 'Fight Club è un film che ti fa riflettere sulla società moderna e il consumismo. La regia di David Fincher è impeccabile.', true),
(1, 2, 'Il migliore di sempre', 'The Godfather rimane ancora oggi uno dei migliori film mai realizzati. Ogni scena è perfetta.', true),
(2, 4, 'Serie incredibile', 'Breaking Bad ha una narrazione perfetta dal primo all''ultimo episodio. Bryan Cranston è straordinario.', false);

-- Insert sample watchlist items
INSERT INTO watchlists (user_id, media_id, status, priority) VALUES 
(1, 3, 'completed', 1),
(1, 4, 'want_to_watch', 2),
(2, 1, 'completed', 0),
(2, 2, 'watching', 1)
ON CONFLICT (user_id, media_id) DO NOTHING;