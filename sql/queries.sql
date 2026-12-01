
-- ============================================
-- SEMANA 2 - DÍA 1
-- FUNDAMENTOS DE SQL CON POSTGRESQL
-- Proyecto: FastAPI Tasks
-- Base de datos: fastapi_tasks
-- ============================================


-- 1. Consultar todos los usuarios

SELECT *
FROM users;


-- 2. Consultar todas las tareas

SELECT *
FROM items;


-- 3. Consultar las tareas pendientes

SELECT *
FROM items
WHERE is_done = FALSE;


-- 4. Consultar las tareas completadas

SELECT *
FROM items
WHERE is_done = TRUE;


-- 5. Relacionar usuarios con sus tareas

SELECT
    users.name,
    items.text
FROM users
INNER JOIN items
    ON users.id = items.user_id;


-- 6. Mostrar tareas pendientes con el nombre
-- del usuario correspondiente

SELECT
    users.name,
    items.text
FROM users
INNER JOIN items
    ON users.id = items.user_id
WHERE items.is_done = FALSE;


-- 7. Mostrar tareas completadas
-- ordenadas alfabéticamente por usuario

SELECT
    users.name,
    items.text
FROM users
INNER JOIN items
    ON users.id = items.user_id
WHERE items.is_done = TRUE
ORDER BY users.name ASC;


-- 8. Contar todas las tareas

SELECT COUNT(*) AS total_tasks
FROM items;


-- 9. Contar tareas agrupadas por usuario

SELECT
    user_id,
    COUNT(*) AS total_tasks
FROM items
GROUP BY user_id;


-- 10. Contar tareas de cada usuario
-- mostrando su nombre

SELECT
    users.name,
    COUNT(*) AS total_tasks
FROM users
INNER JOIN items
    ON users.id = items.user_id
GROUP BY users.id, users.name
ORDER BY total_tasks DESC;


-- 11. Contar tareas pendientes por usuario

SELECT
    users.name,
    COUNT(*) AS pending_tasks
FROM users
INNER JOIN items
    ON users.id = items.user_id
WHERE items.is_done = FALSE
GROUP BY users.id, users.name
ORDER BY pending_tasks DESC;


-- 12. Mostrar usuarios con más de dos
-- tareas pendientes

SELECT
    users.name,
    COUNT(*) AS pending_tasks
FROM users
INNER JOIN items
    ON users.id = items.user_id
WHERE items.is_done = FALSE
GROUP BY users.id, users.name
HAVING COUNT(*) > 2
ORDER BY pending_tasks DESC;


-- ============================================
-- CONSULTAS PARA MODIFICAR DATOS
-- Ejecutar individualmente cuando sea necesario
-- ============================================


-- 13. Marcar una tarea como completada
-- Ejemplo: tarea con ID 1

-- UPDATE items
-- SET is_done = TRUE
-- WHERE id = 1;


-- 14. Actualizar una tarea y mostrar
-- el registro modificado

-- UPDATE items
-- SET is_done = TRUE
-- WHERE id = 1
-- RETURNING *;


-- 15. Consultar una tarea específica

SELECT *
FROM items
WHERE id = 1;


-- 16. Eliminar una tarea
-- Ejemplo: tarea con ID 2

-- DELETE FROM items
-- WHERE id = 2;


-- 17. Eliminar una tarea y mostrar
-- el registro eliminado

-- DELETE FROM items
-- WHERE id = 2
-- RETURNING *;


-- 18. Comprobar si una tarea fue eliminada

SELECT *
FROM items
WHERE id = 2;
