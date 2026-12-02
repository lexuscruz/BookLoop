<?php
declare(strict_types=1);
if (PHP_SAPI !== 'cli') {
    exit();
}
if (!in_array('sqlite', PDO::getAvailableDrivers(), true)) {
    fwrite(STDERR, "Activa extension=pdo_sqlite en php.ini. Ejecuta php --ini y php -m.\n");
    exit(1);
}
$path = getenv('BOOKLOOP_DB') ?: __DIR__ . '/../storage/bookloop.sqlite';
if (!is_dir(dirname($path))) {
    mkdir(dirname($path), 0700, true);
}
$pdo = new PDO('sqlite:' . $path, null, null, [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]);
$pdo->exec(file_get_contents(__DIR__ . '/../database/schema.sql'));
if ($pdo->query('SELECT count(*) FROM users')->fetchColumn()) {
    echo "La base ya está inicializada. No se modificaron los datos.\n";
    exit();
}
$pdo->beginTransaction();
$insert = $pdo->prepare('INSERT INTO users(name,email,password,role) VALUES(?,?,?,?)');
$accounts = [
    ['Administrador demo', 'admin@bookloop.test', 'admin'],
    ['Estudiante prestador', 'prestador@bookloop.test', 'student'],
    ['Estudiante lector', 'lector@bookloop.test', 'student'],
];
$credentials = [];
foreach ($accounts as [$name, $email, $role]) {
    $password = 'Bl!' . bin2hex(random_bytes(8)) . '9A';
    $insert->execute([$name, $email, password_hash($password, PASSWORD_DEFAULT), $role]);
    $credentials[] = "$email  $password";
}
$pdo->exec(file_get_contents(__DIR__ . '/../database/seed.sql'));
$pdo->commit();
echo "Base creada. Guarda estas claves locales: se muestran solo una vez. No las publiques.\n" .
    implode("\n", $credentials) .
    "\n";
