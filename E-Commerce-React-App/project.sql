CREATE DATABASE IF NOT EXISTS Marketlane
CHARACTER SET utf8mb4;

USE Marketlane;

CREATE  TABLE if not exists users (
	ID int auto_increment primary KEY,
    EMAIL varchar(254) not null unique,
    password_hash varchar(255) not null,
    is_verified boolean not null default false,
    created_at timestamp not null default current_timestamp
    );
