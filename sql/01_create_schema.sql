CREATE DATABASE ecommerce_analytics;

USE ecommerce_analytics;

SHOW DATABASES;

CREATE TABLE events (
    event_time DATETIME,
    event_type VARCHAR(20),
    product_id BIGINT,
    category_id BIGINT,
    category_code VARCHAR(150),
    brand VARCHAR(100),
    price DECIMAL(12, 2),
    user_id BIGINT,
    user_session VARCHAR(50)
);