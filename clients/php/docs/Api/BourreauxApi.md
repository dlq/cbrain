# Swagger\Client\BourreauxApi



All URIs are relative to http://localhost, except if the operation defines another base path.

| Method | HTTP request | Description |
| ------------- | ------------- | ------------- |
| [**getBourreaux()**](BourreauxApi.md#getBourreaux) | **GET** /bourreaux | Get a list of the Bourreaux available to be used by the current user. |
| [**getBourreauxId()**](BourreauxApi.md#getBourreauxId) | **GET** /bourreaux/{id} | Get information about a Bourreau. |


## `getBourreaux()`

```php
getBourreaux($page, $per_page): \Swagger\Client\Model\Bourreau[]
```

Get a list of the Bourreaux available to be used by the current user.

Lists execution servers (Bourreaux).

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


$apiInstance = new Swagger\Client\Api\BourreauxApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$page = 56; // int | Page number when paginating. See also the per_page parameter
$per_page = 56; // int | Size of each page when paginating. See also the page parameter

try {
    $result = $apiInstance->getBourreaux($page, $per_page);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling BourreauxApi->getBourreaux: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **page** | **int**| Page number when paginating. See also the per_page parameter | [optional] |
| **per_page** | **int**| Size of each page when paginating. See also the page parameter | [optional] |

### Return type

[**\Swagger\Client\Model\Bourreau[]**](../Model/Bourreau.md)

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`, `application/xml`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `getBourreauxId()`

```php
getBourreauxId($id): \Swagger\Client\Model\Bourreau
```

Get information about a Bourreau.

Returns the execution server with the given ID.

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


$apiInstance = new Swagger\Client\Api\BourreauxApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 56; // int | ID of the Bourreau to get information on.

try {
    $result = $apiInstance->getBourreauxId($id);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling BourreauxApi->getBourreauxId: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **int**| ID of the Bourreau to get information on. | |

### Return type

[**\Swagger\Client\Model\Bourreau**](../Model/Bourreau.md)

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`, `application/xml`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)
