<?php

require __DIR__ . '/../php/vendor/autoload.php';

use GuzzleHttp\Client;
use Swagger\Client\Api\SessionsApi;
use Swagger\Client\Api\TagsApi;
use Swagger\Client\ApiException;
use Swagger\Client\Configuration;
use Swagger\Client\Model\CreateTagRequest;
use Swagger\Client\Model\CreateTagRequestTag;

$http = new Client(['headers' => ['Accept' => 'application/json']]);
$anonymous = (new Configuration())->setHost(getenv('CBRAIN_URL'));
$session = (new SessionsApi($http, $anonymous))->postSession(
    getenv('CBRAIN_LOGIN'),
    getenv('CBRAIN_PASSWORD')
);
$token = $session->getCbrainApiToken();
if (!$token) {
    throw new RuntimeException('Login did not return a token');
}

try {
    (new TagsApi($http, $anonymous))->listTags();
    throw new RuntimeException('Request without a token did not return 401');
} catch (ApiException $error) {
    if ($error->getCode() !== 401) {
        throw $error;
    }
}

$query = (clone $anonymous)->setApiKey('cbrain_api_token', $token);
$header = (clone $anonymous)->setApiKey('Authorization', 'Token token="' . $token . '"');
$queryTags = new TagsApi($http, $query);
$headerTags = new TagsApi($http, $header);
$name = 'sdk-php-' . bin2hex(random_bytes(6));
$tag = $queryTags->createTag(new CreateTagRequest([
    'tag' => new CreateTagRequestTag(['name' => $name]),
]));
try {
    if ($headerTags->getTag($tag->getId())->getName() !== $name) {
        throw new RuntimeException('Read did not return the created tag');
    }
} finally {
    $queryTags->deleteTag($tag->getId());
    (new SessionsApi($http, $header))->deleteSession();
}

echo "PHP client smoke test passed\n";
