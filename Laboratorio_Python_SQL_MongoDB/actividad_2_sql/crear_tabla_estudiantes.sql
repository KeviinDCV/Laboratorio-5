-- Crear tabla de estudiantes

DROP TABLE IF EXISTS Estudiantes;

CREATE TABLE Estudiantes (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(50) NOT NULL,
    edad INT NOT NULL,
    ciudad VARCHAR(50) NOT NULL
);

DESCRIBE Estudiantes;

-- Comandos útiles
SHOW TABLES;
SHOW CREATE TABLE Estudiantes;
