CREATE DATABASE IF NOT EXISTS E_commerce_shop
CHARACTER SET utf8mb4;

USE E_commerce_shop;

CREATE TABLE IF NOT EXISTS products(
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    NAME VARCHAR(100) NOT NULL,
    PRICE DECIMAL(10,2) NOT NULL,
    STOCK INT UNSIGNED NOT NULL,
    CONSTRAINT CHK_PRODUCT_PRICE_POSITIVE CHECK (PRICE > 0)
);
CREATE TABLE categories (
	id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(64) NOT NULL UNIQUE
    ) ENGINE = InnoDB;
desc categories;
ALTER TABLE products ADD COLUMN category_id INT NULL,
ADD CONSTRAINT fk_products_category
FOREIGN KEY (category_id) references categories (id); 

INSERT into categories(name) values('Electronics'),('fashion shop'),('Furniture');
select * from categories;
select id, name from categories ORDER BY id;

UPDATE products AS p
JOIN categories AS c
    ON c.name = 'Electronics'
SET p.category_id = c.id
WHERE p.name IN ('monitor','wireless mouse pro', 'gaming mouse','apple','ear phones ','USB-C cable');
COMMIT;

UPDATE products AS p
JOIN categories AS c
    ON c.name = 'fashion shop'
SET p.category_id = c.id
WHERE p.name ='Suits';
COMMIT;

UPDATE products AS p
JOIN categories AS c
    ON c.name = 'Furniture'
SET p.category_id = c.id
WHERE p.name IN ('Laptop stand');
COMMIT;

select * from products;
select * from categories;
SHOW TABLES;
DESC PRODUCTS;
select * from products;