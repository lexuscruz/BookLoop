<?php
declare(strict_types=1);
date_default_timezone_set('America/Mexico_City');
function db(): PDO
{
    static $db;
    if (!$db) {
        $path = getenv('BOOKLOOP_DB') ?: __DIR__ . '/../storage/bookloop.sqlite';
        if (!is_file($path)) {
            throw new RuntimeException('Inicializa la base con php scripts/init.php');
        }
        $db = new PDO('sqlite:' . $path, null, null, [
            PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
            PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        ]);
        $db->exec('PRAGMA foreign_keys=ON; PRAGMA busy_timeout=5000');
    }
    return $db;
}
function query(string $sql, array $args = []): PDOStatement
{
    $s = db()->prepare($sql);
    $s->execute($args);
    return $s;
}
function fail(string $message, int $code = 422): never
{
    throw new DomainException($message, $code);
}
function field(array $d, string $key, int $max = 100): string
{
    $v = trim((string) ($d[$key] ?? ''));
    if ($v === '' || strlen($v) > $max) {
        fail("El campo $key es obligatorio y admite hasta $max caracteres.");
    }
    return $v;
}
function current_user(): ?array
{
    return isset($_SESSION['uid'])
        ? (query('SELECT id,name,email,role FROM users WHERE id=?', [$_SESSION['uid']])->fetch() ?:
            null)
        : null;
}
function required_user(): array
{
    $u = current_user();
    if (!$u) {
        fail('Inicia sesión para continuar.', 401);
    }
    return $u;
}
function owns(array $u, int $owner): void
{
    if ($u['role'] !== 'admin' && (int) $u['id'] !== $owner) {
        fail('No tienes permiso para esta operación.', 403);
    }
}
function find_copy(int $id): array
{
    $c = query(
        'SELECT c.*,b.archived AS book_archived FROM copies c JOIN books b ON b.id=c.book_id WHERE c.id=?',
        [$id],
    )->fetch();
    if (!$c) {
        fail('Ejemplar no encontrado.', 404);
    }
    return $c;
}
function valid_date(string $value): string
{
    $date = DateTimeImmutable::createFromFormat('!Y-m-d', $value);
    if (!$date || $date->format('Y-m-d') !== $value) {
        fail('Fecha inválida. Usa año-mes-día.');
    }
    return $value;
}
function transaction(callable $fn): mixed
{
    // IMMEDIATE serializa aprobaciones concurrentes antes de consultar disponibilidad.
    db()->exec('BEGIN IMMEDIATE');
    try {
        $result = $fn();
        db()->exec('COMMIT');
        return $result;
    } catch (Throwable $e) {
        db()->exec('ROLLBACK');
        throw $e;
    }
}
