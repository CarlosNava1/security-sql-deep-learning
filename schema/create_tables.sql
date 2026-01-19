CREATE TABLE users (
    user_id INTEGER PRIMARY KEY,
    username TEXT NOT NULL,
    department TEXT
);

CREATE TABLE devices (
    device_id INTEGER PRIMARY KEY,
    user_id INTEGER,
    ip_address TEXT,
    location TEXT,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

CREATE TABLE auth_logs (
    log_id INTEGER PRIMARY KEY,
    user_id INTEGER,
    device_id INTEGER,
    event_time TIMESTAMP,
    action TEXT,
    success INTEGER,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (device_id) REFERENCES devices(device_id)
);
