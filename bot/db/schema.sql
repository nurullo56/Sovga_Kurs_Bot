CREATE TABLE IF NOT EXISTS users (
    tg_id INTEGER PRIMARY KEY,
    full_name TEXT NOT NULL,
    created_at INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE TABLE IF NOT EXISTS campaigns (
    id INTEGER PRIMARY KEY,
    starts_at INTEGER NOT NULL,
    ends_at INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS referrals (
    invitee_id INTEGER PRIMARY KEY REFERENCES users(tg_id),
    referrer_id INTEGER NOT NULL REFERENCES users(tg_id),
    campaign_id INTEGER NOT NULL REFERENCES campaigns(id),
    confirmed_at INTEGER,
    is_active INTEGER NOT NULL DEFAULT 1,
    unsubscribed_at INTEGER
);
CREATE INDEX IF NOT EXISTS ix_referrals_referrer
    ON referrals(campaign_id, referrer_id);
CREATE TABLE IF NOT EXISTS courses (
    id INTEGER PRIMARY KEY,
    campaign_id INTEGER NOT NULL REFERENCES campaigns(id),
    title TEXT NOT NULL,
    required_refs INTEGER NOT NULL CHECK (required_refs > 0),
    chat_id INTEGER NOT NULL,
    is_active INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE IF NOT EXISTS grants (
    user_id INTEGER NOT NULL,
    course_id INTEGER NOT NULL REFERENCES courses(id),
    PRIMARY KEY (user_id, course_id)
);
CREATE TABLE IF NOT EXISTS reminders (
    user_id INTEGER NOT NULL,
    course_id INTEGER NOT NULL REFERENCES courses(id),
    reminded_at INTEGER NOT NULL DEFAULT (unixepoch()),
    PRIMARY KEY (user_id, course_id)
);
CREATE TABLE IF NOT EXISTS required_channels (
    chat_id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    invite_link TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS admins (
    tg_id INTEGER PRIMARY KEY,
    added_by INTEGER,
    created_at INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE TABLE IF NOT EXISTS welcome_post (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    photo_file_id TEXT,
    caption TEXT NOT NULL,
    updated_at INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE TABLE IF NOT EXISTS subscribe_post (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    photo_file_id TEXT,
    caption TEXT NOT NULL,
    updated_at INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE TABLE IF NOT EXISTS user_devices (
    user_id INTEGER PRIMARY KEY REFERENCES users(tg_id),
    device_id TEXT NOT NULL,
    is_multi_account INTEGER NOT NULL DEFAULT 0,
    created_at INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS ix_user_devices_device_id ON user_devices(device_id);
CREATE TABLE IF NOT EXISTS custom_emojis (
    name TEXT PRIMARY KEY,
    emoji_id TEXT NOT NULL,
    updated_at INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE TABLE IF NOT EXISTS invite_post (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    photo_file_id TEXT,
    caption TEXT,
    updated_at INTEGER NOT NULL DEFAULT (unixepoch())
);


