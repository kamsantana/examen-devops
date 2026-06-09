CREATE TABLE productos(
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100),
    precio NUMERIC(10,2),
    stock INTEGER
);

INSERT INTO productos(nombre,precio,stock) VALUES
('Laptop Lenovo',850.50,10),
('Mouse Logitech',20.99,50),
('Teclado Redragon',35.75,25),
('Monitor Samsung',220.00,8),
('Impresora Epson',180.50,12);