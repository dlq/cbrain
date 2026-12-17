# Swagger\Client\SessionsApi



All URIs are relative to http://localhost, except if the operation defines another base path.

| Method | HTTP request | Description |
| ------------- | ------------- | ------------- |
| [**deleteSession()**](SessionsApi.md#deleteSession) | **DELETE** /session | Destroy the current session |
| [**getSession()**](SessionsApi.md#getSession) | **GET** /session | Get session information |
| [**postSession()**](SessionsApi.md#postSession) | **POST** /session | Create a new session |


## `deleteSession()`

```php
deleteSession()
```

Destroy the current session

Ends the active session and invalidates its API token.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure API key authorization: BrainPortalSessionHeader
$config = Swagger\Client\Configuration::getDefaultConfiguration()->setApiKey('Authorization', 'YOUR_API_KEY');
// Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
// $config = Swagger\Client\Configuration::getDefaultConfiguration()->setApiKeyPrefix('Authorization', 'Bearer');

// Configure API key authorization: BrainPortalSession
$config = Swagger\Client\Configuration::getDefaultConfiguration()->setApiKey('cbrain_api_token', 'YOUR_API_KEY');
// Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
// $config = Swagger\Client\Configuration::getDefaultConfiguration()->setApiKeyPrefix('cbrain_api_token', 'Bearer');


$apiInstance = new Swagger\Client\Api\SessionsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);

try {
    $apiInstance->deleteSession();
} catch (Exception $e) {
    echo 'Exception when calling SessionsApi->deleteSession: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `getSession()`

```php
getSession(): \Swagger\Client\Model\SessionInfo
```

Get session information

Returns the active session's API token and user ID.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure API key authorization: BrainPortalSessionHeader
$config = Swagger\Client\Configuration::getDefaultConfiguration()->setApiKey('Authorization', 'YOUR_API_KEY');
// Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
// $config = Swagger\Client\Configuration::getDefaultConfiguration()->setApiKeyPrefix('Authorization', 'Bearer');

// Configure API key authorization: BrainPortalSession
$config = Swagger\Client\Configuration::getDefaultConfiguration()->setApiKey('cbrain_api_token', 'YOUR_API_KEY');
// Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
// $config = Swagger\Client\Configuration::getDefaultConfiguration()->setApiKeyPrefix('cbrain_api_token', 'Bearer');


$apiInstance = new Swagger\Client\Api\SessionsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);

try {
    $result = $apiInstance->getSession();
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SessionsApi->getSession: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

This endpoint does not need any parameter.

### Return type

[**\Swagger\Client\Model\SessionInfo**](../Model/SessionInfo.md)

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`, `application/xml`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `postSession()`

```php
postSession($login, $password): \Swagger\Client\Model\SessionInfo
```

Create a new session

Authenticates a user and returns a session token. Reuses the active session if the caller is already logged in.  ### Use the session token  Save the `cbrain_api_token` returned in the JSON response to `POST /session.json` as `CBRAIN_API_TOKEN`. Send it with each authenticated request. For example, list tags over HTTPS using Rails HTTP token authentication:  ```sh curl -H \"Authorization: Token token=\\\"$CBRAIN_API_TOKEN\\\"\" \\   'https://portal.example.org/tags.json' ```  Clients configured for the OpenAPI query parameter can send the same token as `cbrain_api_token`:  ```sh curl --get --data-urlencode \"cbrain_api_token=$CBRAIN_API_TOKEN\" \\   'https://portal.example.org/tags.json' ```  Treat the token like a password. Prefer the header in manual requests to keep the token out of URLs.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');



$apiInstance = new Swagger\Client\Api\SessionsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client()
);
$login = 'login_example'; // string | The username of the user trying to connect.
$password = 'password_example'; // string | The password of the user

try {
    $result = $apiInstance->postSession($login, $password);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SessionsApi->postSession: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **login** | **string**| The username of the user trying to connect. | |
| **password** | **string**| The password of the user | |

### Return type

[**\Swagger\Client\Model\SessionInfo**](../Model/SessionInfo.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: `application/x-www-form-urlencoded`
- **Accept**: `application/json`, `application/xml`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)
