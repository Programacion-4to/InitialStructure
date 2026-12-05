-- =====================================================================
-- UBER (práctica para el examen)
-- 1. En pgAdmin: crear una base llamada uber_practica.
-- 2. Clic derecho sobre la base -> Query Tool.
-- 3. Pegar TODO este archivo y ejecutarlo (F5).
-- Para empezar de cero: volver a ejecutarlo (los DROP borran todo primero).
-- =====================================================================

DROP TABLE IF EXISTS cargos, viajes, metodos_pago, vehiculos, tarifas, conductores, pasajeros CASCADE;

CREATE TABLE tarifas (
    id SERIAL PRIMARY KEY,
    categoria VARCHAR(20) NOT NULL UNIQUE CHECK (categoria IN ('economico', 'confort', 'premium')),
    precio_base NUMERIC(10, 2) NOT NULL CHECK (precio_base > 0),
    precio_por_km NUMERIC(10, 2) NOT NULL CHECK (precio_por_km > 0)
);

CREATE TABLE pasajeros (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    telefono VARCHAR(30) NOT NULL
);

CREATE TABLE conductores (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    licencia VARCHAR(50) NOT NULL UNIQUE,
    calificacion_promedio NUMERIC(3, 2) NOT NULL DEFAULT 0
        CHECK (calificacion_promedio >= 0 AND calificacion_promedio <= 5),
    disponible BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE vehiculos (
    id SERIAL PRIMARY KEY,
    conductor_id INTEGER NOT NULL REFERENCES conductores(id),
    patente VARCHAR(20) NOT NULL UNIQUE,
    modelo VARCHAR(50) NOT NULL,
    anio INTEGER NOT NULL,
    categoria VARCHAR(20) NOT NULL CHECK (categoria IN ('economico', 'confort', 'premium'))
);

CREATE TABLE metodos_pago (
    id SERIAL PRIMARY KEY,
    pasajero_id INTEGER NOT NULL REFERENCES pasajeros(id),
    tipo VARCHAR(30) NOT NULL
        CHECK (tipo IN ('tarjeta_credito', 'tarjeta_debito', 'efectivo', 'billetera_virtual')),
    ultimos_digitos CHAR(4)
);

CREATE TABLE viajes (
    id SERIAL PRIMARY KEY,
    pasajero_id INTEGER NOT NULL REFERENCES pasajeros(id),
    conductor_id INTEGER REFERENCES conductores(id),
    vehiculo_id INTEGER REFERENCES vehiculos(id),
    metodo_pago_id INTEGER NOT NULL REFERENCES metodos_pago(id),
    categoria VARCHAR(20) NOT NULL CHECK (categoria IN ('economico', 'confort', 'premium')),
    origen TEXT NOT NULL,
    destino TEXT NOT NULL,
    distancia_km NUMERIC(10, 2) NOT NULL CHECK (distancia_km > 0),
    fecha_solicitud TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_inicio TIMESTAMP,
    fecha_fin TIMESTAMP,
    estado VARCHAR(20) NOT NULL DEFAULT 'pendiente'
        CHECK (estado IN ('pendiente', 'asignado', 'en_curso', 'finalizado', 'cancelado', 'sin_conductor')),
    tarifa_final NUMERIC(10, 2) NOT NULL
);

CREATE TABLE cargos (
    id SERIAL PRIMARY KEY,
    viaje_id INTEGER NOT NULL REFERENCES viajes(id),
    monto NUMERIC(10, 2) NOT NULL,
    motivo VARCHAR(100) NOT NULL
);

-- ============================ DATOS DE EJEMPLO ============================

INSERT INTO tarifas (categoria, precio_base, precio_por_km) VALUES
    ('economico', 1500, 400),
    ('confort',   2200, 550),
    ('premium',   3500, 800);

INSERT INTO pasajeros (nombre, email, telefono) VALUES
    ('Valentina Ríos',  'valentina.rios@example.com',  '11 5555-2001'),
    ('Mateo Sosa',      'mateo.sosa@example.com',      '11 5555-2002'),
    ('Camila Torres',   'camila.torres@example.com',   '11 5555-2003'),
    ('Benjamín López',  'benjamin.lopez@example.com',  '11 5555-2004'),
    ('Julieta Romero',  'julieta.romero@example.com',  '11 5555-2005');

INSERT INTO conductores (nombre, licencia, calificacion_promedio, disponible) VALUES
    ('Carlos Méndez',   'B1234567', 4.80, TRUE),
    ('Laura Giménez',   'B2345678', 4.55, TRUE),
    ('Diego Fernández', 'B3456789', 4.20, FALSE),
    ('Paula Acosta',    'B4567890', 4.90, TRUE),
    ('Martín Herrera',  'B5678901', 3.95, TRUE);

INSERT INTO vehiculos (conductor_id, patente, modelo, anio, categoria) VALUES
    (1, 'AB123CD', 'Fiat Cronos',      2021, 'economico'),
    (2, 'AC456EF', 'Toyota Corolla',   2022, 'confort'),
    (3, 'AD789GH', 'Chevrolet Onix',   2020, 'economico'),
    (4, 'AE012IJ', 'Audi A4',          2023, 'premium'),
    (5, 'AF345KL', 'Volkswagen Vento', 2021, 'confort');

INSERT INTO metodos_pago (pasajero_id, tipo, ultimos_digitos) VALUES
    (1, 'tarjeta_credito',   '4242'),
    (1, 'efectivo',          NULL),
    (2, 'tarjeta_debito',    '1881'),
    (3, 'billetera_virtual', NULL),
    (4, 'efectivo',          NULL),
    (5, 'tarjeta_credito',   '0005');

-- Las tarifas siguen la regla: precio_base + precio_por_km * km (los km después del 20 cuestan la mitad)
INSERT INTO viajes (pasajero_id, conductor_id, vehiculo_id, metodo_pago_id, categoria, origen, destino,
                    distancia_km, fecha_solicitud, fecha_inicio, fecha_fin, estado, tarifa_final) VALUES
    (1, 1, 1, 1, 'economico', 'Palermo',  'Recoleta',   4.00, NOW() - INTERVAL '3 days', NOW() - INTERVAL '3 days', NOW() - INTERVAL '3 days', 'finalizado', 3100.00),
    (2, 3, 3, 3, 'economico', 'Belgrano', 'Aeroparque', 6.50, NOW() - INTERVAL '1 hour', NOW() - INTERVAL '50 minutes', NULL,              'en_curso',   4100.00),
    (3, NULL, NULL, 4, 'confort', 'Caballito', 'Ezeiza',  30.00, NOW() - INTERVAL '10 minutes', NULL, NULL, 'pendiente', 15950.00),
    (5, NULL, NULL, 6, 'premium', 'Núñez',     'Tigre',   25.00, NOW() - INTERVAL '5 minutes',  NULL, NULL, 'pendiente', 21500.00);
