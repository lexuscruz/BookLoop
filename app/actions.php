<?php
declare(strict_types=1);
require_once __DIR__ . '/bootstrap.php';
function action(string $action, array $d): array
{
    if (in_array($action, ['register', 'login'], true)) {
        $email = strtolower(field($d, 'email', 254));
        $password = (string) ($d['password'] ?? '');
        if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
            fail('Correo electrónico inválido.');
        }
        if ($action === 'register') {
            $name = field($d, 'name', 80);
            if (
                strlen($password) < 8 ||
                strlen($password) > 64 ||
                !preg_match('/[A-Z]/', $password) ||
                !preg_match('/[a-z]/', $password) ||
                !preg_match('/[0-9]/', $password) ||
                !preg_match('/[^a-zA-Z0-9]/', $password)
            ) {
                fail('Contraseña: 8–64 caracteres, mayúscula, minúscula, número y símbolo.');
            }
            if (query('SELECT id FROM users WHERE email=?', [$email])->fetch()) {
                fail('El correo ya está registrado.');
            }
            query('INSERT INTO users(name,email,password) VALUES(?,?,?)', [
                $name,
                $email,
                password_hash($password, PASSWORD_DEFAULT),
            ]);
            $id = (int) db()->lastInsertId();
        } else {
            $attempt = query('SELECT * FROM login_attempts WHERE email=?', [$email])->fetch();
            if ($attempt && $attempt['failures'] >= 5 && time() - $attempt['last_attempt'] < 300) {
                fail('Demasiados intentos. Espera cinco minutos.', 429);
            }
            $u = query('SELECT * FROM users WHERE email=?', [$email])->fetch();
            if (!$u || !password_verify($password, $u['password'])) {
                $n =
                    $attempt && time() - $attempt['last_attempt'] < 300
                        ? (int) $attempt['failures'] + 1
                        : 1;
                query(
                    'INSERT INTO login_attempts VALUES(?,?,?) ON CONFLICT(email) DO UPDATE SET failures=excluded.failures,last_attempt=excluded.last_attempt',
                    [$email, $n, time()],
                );
                fail('Correo o contraseña incorrectos.', 401);
            }
            query('DELETE FROM login_attempts WHERE email=?', [$email]);
            $id = (int) $u['id'];
        }
        session_regenerate_id(true);
        $_SESSION['uid'] = $id;
        $_SESSION['csrf'] = bin2hex(random_bytes(32));
        return ['user' => current_user(), 'csrf' => $_SESSION['csrf']];
    }
    $u = required_user();
    $uid = (int) $u['id'];
    $id = (int) ($d['id'] ?? 0);
    if ($action === 'logout') {
        $_SESSION = [];
        session_regenerate_id(true);
        return ['ok' => true];
    }
    if (in_array($action, ['book_delete', 'copy_delete'], true)) {
        fail('CRUD de edición y bajas disponible en semana 2.', 404);
    }
    if ($action === 'book_save') {
        if ($id) {
            fail('Edición disponible en semana 2.', 404);
        }
        $title = field($d, 'title');
        $author = field($d, 'author');
        $genre = field($d, 'genre', 50);
        $description = trim((string) ($d['description'] ?? ''));
        if (strlen($description) > 2000) {
            fail('Descripción demasiado larga.');
        }
        if ($id) {
            $b = query('SELECT * FROM books WHERE id=? AND archived=0', [$id])->fetch();
            if (!$b) {
                fail('Libro no encontrado.', 404);
            }
            owns($u, (int) $b['creator_id']);
        }
        if (
            query('SELECT id FROM books WHERE title=? AND author=? AND id<>?', [
                $title,
                $author,
                $id,
            ])->fetch()
        ) {
            fail('Este título y autor ya existen; agrega un ejemplar al libro existente.');
        }
        if ($id) {
            query('UPDATE books SET title=?,author=?,genre=?,description=? WHERE id=?', [
                $title,
                $author,
                $genre,
                $description,
                $id,
            ]);
        } else {
            query(
                'INSERT INTO books(title,author,genre,description,creator_id) VALUES(?,?,?,?,?)',
                [$title, $author, $genre, $description, $uid],
            );
            $id = (int) db()->lastInsertId();
        }
        return ['id' => $id];
    }
    if ($action === 'book_delete') {
        return transaction(function () use ($u, $id) {
            $b = query('SELECT * FROM books WHERE id=? AND archived=0', [$id])->fetch();
            if (!$b) {
                fail('Libro no encontrado.', 404);
            }
            if ($u['role'] !== 'admin') {
                fail('Solo el administrador puede retirar libros del catálogo.', 403);
            }
            if (
                query("SELECT id FROM copies WHERE book_id=? AND status='loaned'", [$id])->fetch()
            ) {
                fail('No puedes retirar un libro con préstamos activos.', 409);
            }
            query(
                "UPDATE requests SET status='rejected' WHERE status='pending' AND copy_id IN(SELECT id FROM copies WHERE book_id=?)",
                [$id],
            );
            query("UPDATE copies SET status='archived' WHERE book_id=?", [$id]);
            query('UPDATE books SET archived=1 WHERE id=?', [$id]);
            return ['ok' => true];
        });
    }
    if ($action === 'copy_save') {
        if ($id) {
            fail('Edición disponible en semana 2.', 404);
        }
        $condition = field($d, 'condition');
        if (!in_array($condition, ['Nuevo', 'Bueno', 'Usado'], true)) {
            fail('Condición inválida.');
        }
        if ($id) {
            $c = find_copy($id);
            owns($u, (int) $c['owner_id']);
            if ($c['status'] !== 'available') {
                fail('Solo puedes editar ejemplares disponibles.', 409);
            }
            query('UPDATE copies SET condition=? WHERE id=?', [$condition, $id]);
        } else {
            $book = (int) ($d['book_id'] ?? 0);
            if (!query('SELECT id FROM books WHERE id=? AND archived=0', [$book])->fetch()) {
                fail('Libro no encontrado.', 404);
            }
            query('INSERT INTO copies(book_id,owner_id,condition) VALUES(?,?,?)', [
                $book,
                $uid,
                $condition,
            ]);
            $id = (int) db()->lastInsertId();
        }
        return ['id' => $id];
    }
    if ($action === 'copy_delete') {
        return transaction(function () use ($u, $id) {
            $c = find_copy($id);
            owns($u, (int) $c['owner_id']);
            if ($c['status'] !== 'available') {
                fail('No puedes retirar un ejemplar prestado o retirado.', 409);
            }
            query("UPDATE copies SET status='archived' WHERE id=?", [$id]);
            query("UPDATE requests SET status='rejected' WHERE copy_id=? AND status='pending'", [
                $id,
            ]);
            return ['ok' => true];
        });
    }
    fail('Operación no incluida en este corte semanal.', 404);
}
