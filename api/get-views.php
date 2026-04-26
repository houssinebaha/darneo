<?php
/**
 * Retourne tous les compteurs de lectures.
 * GET ou pas de paramètre
 * Retourne: {"slug1": N, "slug2": M, ...}
 */
header('Content-Type: application/json; charset=utf-8');
header('Access-Control-Allow-Origin: *');

$dataFile = dirname(__DIR__) . '/data/article-views.json';

$data = [];
if (file_exists($dataFile)) {
    $raw = @file_get_contents($dataFile);
    $data = json_decode($raw, true) ?: [];
}

echo json_encode($data, JSON_UNESCAPED_UNICODE);
