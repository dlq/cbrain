<?php

require __DIR__ . '/../php/vendor/autoload.php';

use GuzzleHttp\Client;
use Swagger\Client\Api\SessionsApi;
use Swagger\Client\Api\TagsApi;
use Swagger\Client\ApiException;
use Swagger\Client\Configuration;
use Swagger\Client\Model\CreateTagRequest;
use Swagger\Client\Model\CreateTagRequestTag;

$http = new Client(['allow_redirects' => false]);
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

// Exercise the method names and tag wrapper used by the previous client.
$login = (new SessionsApi($http, $anonymous))->sessionPost(
    getenv('CBRAIN_LOGIN'),
    getenv('CBRAIN_PASSWORD')
);
$legacy = (clone $anonymous)->setApiKey('cbrain_api_token', $login->getCbrainApiToken());
$tags = new TagsApi($http, $legacy);
$name = 'legacy-php-' . bin2hex(random_bytes(6));
$tag = $tags->tagsPost(tag_mod_req: new \Swagger\Client\Model\TagModReq([
    'tag' => new \Swagger\Client\Model\Tag(['name' => $name]),
]));
try {
    [$found, $status] = $tags->tagsIdGetWithHttpInfo($tag->getId());
    if ($status !== 200 || $found->getName() !== $name) {
        throw new RuntimeException('Compatibility alias did not return the created tag');
    }
    if ($tags->tagsIdGetAsync($tag->getId())->wait()->getId() !== $tag->getId()) {
        throw new RuntimeException('Async compatibility alias did not return the created tag');
    }
} finally {
    $tags->tagsIdDelete($tag->getId());
    [, $status] = (new SessionsApi($http, $legacy))->sessionDeleteWithHttpInfo();
    if ($status !== 200) {
        throw new RuntimeException('Compatibility logout did not return 200');
    }
}

echo "PHP compatibility aliases passed\n";
