INSERT INTO users VALUES
(1, 'alice', 'IT'),
(2, 'bob', 'Finance'),
(3, 'charlie', 'HR');

INSERT INTO devices VALUES
(1, 1, '192.168.1.10', 'Madrid'),
(2, 2, '192.168.1.20', 'Barcelona'),
(3, 3, '10.0.0.5', 'Remote');

INSERT INTO auth_logs VALUES
(1, 1, 1, '2025-01-17 09:00:00', 'LOGIN', 1),
(2, 1, 1, '2025-01-17 09:05:00', 'LOGIN', 0),
(3, 1, 1, '2025-01-17 09:06:00', 'LOGIN', 0),
(4, 2, 2, '2025-01-17 10:00:00', 'LOGIN', 1),
(5, 3, 3, '2025-01-17 03:00:00', 'LOGIN', 0),
(6, 3, 3, '2025-01-17 03:01:00', 'LOGIN', 0),
(7, 3, 3, '2025-01-17 03:02:00', 'LOGIN', 0);
