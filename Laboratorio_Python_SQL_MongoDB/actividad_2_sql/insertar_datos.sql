-- Insertar datos de estudiantes

INSERT INTO Estudiantes (nombre, edad, ciudad) VALUES
('Juan Pérez', 20, 'Bogotá'),
('Ana García', 22, 'Medellín'),
('Luis Rodríguez', 19, 'Cali'),
('María López', 21, 'Bogotá'),
('Carlos Martínez', 23, 'Medellín');

-- Más estudiantes
INSERT INTO Estudiantes (nombre, edad, ciudad) VALUES
('Diana Torres', 20, 'Cartagena'),
('Roberto Silva', 18, 'Bogotá'),
('Laura Hernández', 24, 'Cali'),
('Pedro González', 22, 'Barranquilla'),
('Sofia Ramírez', 19, 'Medellín'),
('Andrés Morales', 25, 'Bogotá');

-- Verificar inserción
SELECT COUNT(*) FROM Estudiantes;
SELECT * FROM Estudiantes ORDER BY id;

-- Consultas útiles
SELECT * FROM Estudiantes LIMIT 5;
SELECT ciudad, COUNT(*) FROM Estudiantes GROUP BY ciudad;
