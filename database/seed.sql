-- Catálogo de demostración almacenado realmente en SQLite. Usuarios sintéticos creados por init.php.
INSERT INTO books(title,author,genre,description,creator_id) VALUES
('El principito','Antoine de Saint-Exupéry','Literatura','Una historia sobre la amistad, la curiosidad y aquello que no se ve a simple vista.',2),
('Don Quijote de la Mancha','Miguel de Cervantes','Clásicos','Aventuras de un caballero que transforma su mundo a través de los libros.',2),
('Introducción a los algoritmos','Thomas H. Cormen','Computación','Diseño y análisis de algoritmos para estudiantes de ingeniería.',2),
('Cálculo de una variable','James Stewart','Matemáticas','Límites, derivadas e integrales con aplicaciones.',2),
('Frankenstein','Mary Shelley','Literatura','Una novela sobre la creación, la responsabilidad y la condición humana.',2),
('Redes de computadoras','Andrew S. Tanenbaum','Computación','Conceptos fundamentales para comprender la comunicación entre sistemas.',2);
INSERT INTO copies(book_id,owner_id,condition) VALUES(1,2,'Bueno'),(1,2,'Usado'),(2,2,'Bueno'),(3,2,'Bueno'),(4,2,'Usado'),(5,2,'Nuevo'),(6,2,'Bueno');
