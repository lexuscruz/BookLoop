<?php
declare(strict_types=1);
ini_set('session.use_strict_mode', '1');
session_set_cookie_params([
    'httponly' => true,
    'samesite' => 'Lax',
    'secure' => !empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off',
]);
session_start();
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');
require __DIR__ . '/../app/actions.php';
try {
    $_SESSION['csrf'] ??= bin2hex(random_bytes(32));
    if ($_SERVER['REQUEST_METHOD'] === 'GET') {
        $kind = $_GET['view'] ?? 'catalog';
        if ($kind === 'session') {
            $result = [
                'user' => current_user(),
                'csrf' => $_SESSION['csrf'],
                'today' => date('Y-m-d'),
            ];
        } elseif ($kind === 'catalog') {
            $search =
                '%' .
                str_replace(
                    ['\\', '%', '_'],
                    ['\\\\', '\\%', '\\_'],
                    trim((string) ($_GET['q'] ?? '')),
                ) .
                '%';
            $result = [
                'books' => query(
                    <<<'SQL'
                    SELECT b.*,
                        (SELECT count(*) FROM copies c
                         WHERE c.book_id=b.id AND c.status='available') AS available,
                        (SELECT count(*) FROM copies c
                         WHERE c.book_id=b.id AND c.status<>'archived') AS total
                    FROM books b
                    WHERE b.archived=0
                        AND (b.title LIKE ? ESCAPE '\' OR b.author LIKE ? ESCAPE '\')
                    ORDER BY b.title
                    SQL,
                    [$search, $search],
                )->fetchAll(),
            ];
        } elseif ($kind === 'detail') {
            $id = (int) ($_GET['id'] ?? 0);
            $b = query('SELECT * FROM books WHERE id=? AND archived=0', [$id])->fetch();
            if (!$b) {
                fail('Libro no encontrado.', 404);
            }
            $result = [
                'book' => $b,
                'copies' => query(
                    <<<'SQL'
                    SELECT c.*, u.name AS owner
                    FROM copies c
                    JOIN users u ON u.id=c.owner_id
                    WHERE c.book_id=? AND c.status<>'archived'
                    ORDER BY c.id
                    SQL,
                    [$id],
                )->fetchAll(),
            ];
        } elseif ($kind === 'dashboard') {
            $u = required_user();
            $admin = $u['role'] === 'admin';
            $args = $admin ? [] : [$u['id'], $u['id']];
            $where = $admin ? '1=1' : '(c.owner_id=? OR r.borrower_id=?)';
            $requests = query(
                <<<SQL
                SELECT r.*, b.title, c.owner_id, u.name AS borrower
                FROM requests r
                JOIN copies c ON c.id=r.copy_id
                JOIN books b ON b.id=c.book_id
                JOIN users u ON u.id=r.borrower_id
                WHERE $where
                ORDER BY r.id DESC
                SQL,
                $args,
            )->fetchAll();
            $where = $admin ? '1=1' : '(c.owner_id=? OR l.borrower_id=?)';
            $loans = query(
                <<<SQL
                SELECT l.*, b.title, c.owner_id,
                    u.name AS borrower, o.name AS owner
                FROM loans l
                JOIN copies c ON c.id=l.copy_id
                JOIN books b ON b.id=c.book_id
                JOIN users u ON u.id=l.borrower_id
                JOIN users o ON o.id=c.owner_id
                WHERE $where
                ORDER BY l.id DESC
                SQL,
                $args,
            )->fetchAll();
            $result = ['requests' => $requests, 'loans' => $loans];
        } else {
            fail('Consulta desconocida.', 404);
        }
    } elseif ($_SERVER['REQUEST_METHOD'] === 'POST') {
        if (!hash_equals($_SESSION['csrf'], $_SERVER['HTTP_X_CSRF_TOKEN'] ?? '')) {
            fail('Sesión vencida. Actualiza la página.', 403);
        }
        $d = json_decode(file_get_contents('php://input'), true, 32, JSON_THROW_ON_ERROR);
        if (!is_array($d)) {
            fail('Datos inválidos.');
        }
        $result = action((string) ($d['action'] ?? ''), $d);
    } else {
        fail('Método no permitido.', 405);
    }
    echo json_encode($result, JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR);
} catch (DomainException $e) {
    http_response_code($e->getCode() ?: 422);
    echo json_encode(['error' => $e->getMessage()]);
} catch (JsonException $e) {
    http_response_code(400);
    echo json_encode(['error' => 'JSON inválido.']);
} catch (Throwable $e) {
    error_log((string) $e);
    http_response_code(500);
    echo json_encode([
        'error' =>
            'No se pudo completar la operación. Verifica la inicialización de la base o intenta nuevamente.',
    ]);
}
