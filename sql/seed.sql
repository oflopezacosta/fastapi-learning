-- Crear usuarios
INSERT INTO users (name, email)
VALUES
    ('Ana', 'ana@gmail.com'),
    ('Carlos', 'carlos@gmail.com'),
    ('Pedro', 'pedro@gmail.com');


-- Crear tareas
INSERT INTO items (text, is_done, user_id)
VALUES
    ('Estudiar Python', FALSE, 1),
    ('Practicar SQL', TRUE, 1),
    ('Aprender FastAPI', FALSE, 2),
    ('Crear una API', TRUE, 2),
    ('Aprender PostgreSQL', FALSE, 3);