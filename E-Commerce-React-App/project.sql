CREATE DATABASE IF NOT EXISTS ShopeEase
CHARACTER SET utf8mb4;

USE ShopeEase;

CREATE  TABLE if not exists users (
	ID int auto_increment primary KEY,
    name varchar(50) not null,
    EMAIL varchar(254) not null unique,
    password_hash varchar(255) not null,
    is_verified boolean not null default false,
    created_at timestamp not null default current_timestamp
    );
create table if not exists catalog_products(
	id int auto_increment primary key,
    name varchar(100) not null,
    brand varchar(60) not null,
    price decimal(10,2) not null,
    image varchar(255) not null,
    category varchar(20) not null,
    budget varchar(20) not null,
    rating decimal(2,1) not null
);
ALTER TABLE users
	ADD COLUMN otp_hash varchar(255) Null,
    ADD COLUMN otp_expires_at DATETIME NULL,
    ADD COLUMN otp_sent_at DATETIME NULL,
    ADD COLUMN otp_attempts INT UNSIGNED NOT NULL DEFAULT 0;
-- ADD COLUMN name VARCHAR(50) NOT NULL;
INSERT INTO catalog_products
(name, brand, price, image, category, budget, rating)
VALUES
(
    'Premium glass',
    'glass',
    25500,
    'https://images.unsplash.com/photo-1514651029128-173d2e6ea851?q=80&w=685&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D',
    'ceremics',
    'Premium',
    4
);
-- describe users ;
SHOW COLUMNS FROM users;
show tables;
DESC catalog_products;
select count(*) from users;
select * from users;
select * from catalog_products;