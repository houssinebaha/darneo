<?php
/**
 * Incrémente le compteur de lectures d'un article.
 * GET api/track-view.php?article=slug-article
 * Retourne: {"success": true, "views": N}
 */
header('Content-Type: application/json; charset=utf-8');
header('Access-Control-Allow-Origin: *');

$slug = isset($_GET['article']) ? trim($_GET['article']) : '';

// Sécurité : slug alphanumérique et tirets uniquement
if (!preg_match('/^[a-z0-9\-]+$/i', $slug) || strlen($slug) > 120) {
    http_response_code(400);
    echo json_encode(['success' => false, 'error' => 'Invalid slug']);
    exit;
}

$dataFile = dirname(__DIR__) . '/data/article-views.json';

$data = [];
if (file_exists($dataFile)) {
    $raw = @file_get_contents($dataFile);
    $data = json_decode($raw, true) ?: [];
}

if (!isset($data[$slug])) {
    $data[$slug] = 0;
}
$data[$slug] = (int) $data[$slug] + 1;

$ok = @file_put_contents($dataFile, json_encode($data, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT), LOCK_EX);

echo json_encode([
    'success' => (bool) $ok,
    'views' => $data[$slug]
], JSON_UNESCAPED_UNICODE);
