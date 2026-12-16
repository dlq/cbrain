# Swagger\Client\UserfilesApi



All URIs are relative to http://localhost, except if the operation defines another base path.

| Method | HTTP request | Description |
| ------------- | ------------- | ------------- |
| [**deleteUserfilesDeleteFiles()**](UserfilesApi.md#deleteUserfilesDeleteFiles) | **DELETE** /userfiles/delete_files | Delete several files that have been registered as Userfiles |
| [**getUserfiles()**](UserfilesApi.md#getUserfiles) | **GET** /userfiles | List of the Userfiles accessible to the current user. |
| [**getUserfilesId()**](UserfilesApi.md#getUserfilesId) | **GET** /userfiles/{id} | Get information on a Userfile. |
| [**getUserfilesIdContent()**](UserfilesApi.md#getUserfilesIdContent) | **GET** /userfiles/{id}/content | Get the content of a Userfile |
| [**postUserfiles()**](UserfilesApi.md#postUserfiles) | **POST** /userfiles | Creates a new Userfile and upload its content. |
| [**postUserfilesChangeProvider()**](UserfilesApi.md#postUserfilesChangeProvider) | **POST** /userfiles/change_provider | Moves the Userfiles from their current Data Provider to a new one. |
| [**postUserfilesCompress()**](UserfilesApi.md#postUserfilesCompress) | **POST** /userfiles/compress | Compresses many Userfiles each into their own GZIP archive. |
| [**postUserfilesDownload()**](UserfilesApi.md#postUserfilesDownload) | **POST** /userfiles/download | Download several files |
| [**postUserfilesSyncMultiple()**](UserfilesApi.md#postUserfilesSyncMultiple) | **POST** /userfiles/sync_multiple | Syncs Userfiles to the local Data Providers cache. |
| [**postUserfilesUncompress()**](UserfilesApi.md#postUserfilesUncompress) | **POST** /userfiles/uncompress | Uncompresses many Userfiles. |
| [**putUserfilesId()**](UserfilesApi.md#putUserfilesId) | **PUT** /userfiles/{id} | Update information on a Userfile. |


## `deleteUserfilesDeleteFiles()`

```php
deleteUserfilesDeleteFiles($multi_userfiles_mod_req)
```

Delete several files that have been registered as Userfiles

Queues deletion of the selected Userfiles.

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


$apiInstance = new Swagger\Client\Api\UserfilesApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$multi_userfiles_mod_req = new \Swagger\Client\Model\MultiUserfilesModReq(); // \Swagger\Client\Model\MultiUserfilesModReq | The IDs of the files to destroy.

try {
    $apiInstance->deleteUserfilesDeleteFiles($multi_userfiles_mod_req);
} catch (Exception $e) {
    echo 'Exception when calling UserfilesApi->deleteUserfilesDeleteFiles: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **multi_userfiles_mod_req** | [**\Swagger\Client\Model\MultiUserfilesModReq**](../Model/MultiUserfilesModReq.md)| The IDs of the files to destroy. | |

### Return type

void (empty response body)

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `getUserfiles()`

```php
getUserfiles($page, $per_page): \Swagger\Client\Model\Userfile[]
```

List of the Userfiles accessible to the current user.

Lists Userfiles accessible to the authenticated user.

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


$apiInstance = new Swagger\Client\Api\UserfilesApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$page = 56; // int | Page number when paginating. See also the per_page parameter
$per_page = 56; // int | Size of each page when paginating. See also the page parameter

try {
    $result = $apiInstance->getUserfiles($page, $per_page);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling UserfilesApi->getUserfiles: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **page** | **int**| Page number when paginating. See also the per_page parameter | [optional] |
| **per_page** | **int**| Size of each page when paginating. See also the page parameter | [optional] |

### Return type

[**\Swagger\Client\Model\Userfile[]**](../Model/Userfile.md)

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`, `application/xml`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `getUserfilesId()`

```php
getUserfilesId($id): \Swagger\Client\Model\Userfile
```

Get information on a Userfile.

Returns a Userfile's owner, project, description, storage location, and sync status.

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


$apiInstance = new Swagger\Client\Api\UserfilesApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 56; // int | The ID number of the Userfile to get information on.

try {
    $result = $apiInstance->getUserfilesId($id);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling UserfilesApi->getUserfilesId: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **int**| The ID number of the Userfile to get information on. | |

### Return type

[**\Swagger\Client\Model\Userfile**](../Model/Userfile.md)

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`, `application/xml`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `getUserfilesIdContent()`

```php
getUserfilesIdContent($id): \SplFileObject
```

Get the content of a Userfile

Downloads the contents of a Userfile.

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


$apiInstance = new Swagger\Client\Api\UserfilesApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 56; // int | The ID number of the Userfile to download

try {
    $result = $apiInstance->getUserfilesIdContent($id);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling UserfilesApi->getUserfilesIdContent: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **int**| The ID number of the Userfile to download | |

### Return type

**\SplFileObject**

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/*`, `text/*`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `postUserfiles()`

```php
postUserfiles($upload_file, $data_provider_id, $userfile_group_id, $file_type, $_do_extract, $_up_ex_mode): object
```

Creates a new Userfile and upload its content.

Registers an uploaded file as a Userfile owned by the authenticated user.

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


$apiInstance = new Swagger\Client\Api\UserfilesApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$upload_file = '/path/to/file.txt'; // \SplFileObject | File content to upload to CBRAIN
$data_provider_id = 56; // int | The ID of the Data Provider to upload the file to.
$userfile_group_id = 56; // int | ID of the group that will have access to the Userfile
$file_type = 'SingleFile'; // string | The type of the file
$_do_extract = '_do_extract_example'; // string | set to the string 'on' to indicate that the uploaded content is a tar.gz or .zip archive that need to be extracted. See also the parameter _up_ex_mode
$_up_ex_mode = '_up_ex_mode_example'; // string | if '_do_extract' is set to 'on', set this to 'collection' to create a single collection, or 'multiple' to create one file per entry in the uploaded content

try {
    $result = $apiInstance->postUserfiles($upload_file, $data_provider_id, $userfile_group_id, $file_type, $_do_extract, $_up_ex_mode);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling UserfilesApi->postUserfiles: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **upload_file** | **\SplFileObject****\SplFileObject**| File content to upload to CBRAIN | |
| **data_provider_id** | **int**| The ID of the Data Provider to upload the file to. | |
| **userfile_group_id** | **int**| ID of the group that will have access to the Userfile | |
| **file_type** | **string**| The type of the file | [default to &#39;SingleFile&#39;] |
| **_do_extract** | **string**| set to the string &#39;on&#39; to indicate that the uploaded content is a tar.gz or .zip archive that need to be extracted. See also the parameter _up_ex_mode | [optional] |
| **_up_ex_mode** | **string**| if &#39;_do_extract&#39; is set to &#39;on&#39;, set this to &#39;collection&#39; to create a single collection, or &#39;multiple&#39; to create one file per entry in the uploaded content | [optional] |

### Return type

**object**

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: `multipart/form-data`
- **Accept**: `application/json`, `application/xml`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `postUserfilesChangeProvider()`

```php
postUserfilesChangeProvider($multi_userfiles_mod_req)
```

Moves the Userfiles from their current Data Provider to a new one.

Queues a copy or move of the selected Userfiles to another data provider.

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


$apiInstance = new Swagger\Client\Api\UserfilesApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$multi_userfiles_mod_req = new \Swagger\Client\Model\MultiUserfilesModReq(); // \Swagger\Client\Model\MultiUserfilesModReq | The IDs of the files to move.

try {
    $apiInstance->postUserfilesChangeProvider($multi_userfiles_mod_req);
} catch (Exception $e) {
    echo 'Exception when calling UserfilesApi->postUserfilesChangeProvider: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **multi_userfiles_mod_req** | [**\Swagger\Client\Model\MultiUserfilesModReq**](../Model/MultiUserfilesModReq.md)| The IDs of the files to move. | |

### Return type

void (empty response body)

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `postUserfilesCompress()`

```php
postUserfilesCompress($multi_userfiles_mod_req)
```

Compresses many Userfiles each into their own GZIP archive.

Compresses each selected Userfile into its own gzip archive.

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


$apiInstance = new Swagger\Client\Api\UserfilesApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$multi_userfiles_mod_req = new \Swagger\Client\Model\MultiUserfilesModReq(); // \Swagger\Client\Model\MultiUserfilesModReq | The IDs of the files to compress.

try {
    $apiInstance->postUserfilesCompress($multi_userfiles_mod_req);
} catch (Exception $e) {
    echo 'Exception when calling UserfilesApi->postUserfilesCompress: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **multi_userfiles_mod_req** | [**\Swagger\Client\Model\MultiUserfilesModReq**](../Model/MultiUserfilesModReq.md)| The IDs of the files to compress. | |

### Return type

void (empty response body)

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `postUserfilesDownload()`

```php
postUserfilesDownload($multi_userfiles_mod_req): \SplFileObject
```

Download several files

Downloads one Userfile directly or bundles several into a tar.gz archive.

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


$apiInstance = new Swagger\Client\Api\UserfilesApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$multi_userfiles_mod_req = new \Swagger\Client\Model\MultiUserfilesModReq(); // \Swagger\Client\Model\MultiUserfilesModReq | The IDs of the files to be downloaded. If more than one file is specified, they will be zipped into a gzip archive.

try {
    $result = $apiInstance->postUserfilesDownload($multi_userfiles_mod_req);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling UserfilesApi->postUserfilesDownload: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **multi_userfiles_mod_req** | [**\Swagger\Client\Model\MultiUserfilesModReq**](../Model/MultiUserfilesModReq.md)| The IDs of the files to be downloaded. If more than one file is specified, they will be zipped into a gzip archive. | |

### Return type

**\SplFileObject**

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: `application/*`, `text/*`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `postUserfilesSyncMultiple()`

```php
postUserfilesSyncMultiple($multi_userfiles_mod_req)
```

Syncs Userfiles to the local Data Providers cache.

Synchronizes selected Userfiles with the local cache. Run this explicitly when a file changes outside CBRAIN.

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


$apiInstance = new Swagger\Client\Api\UserfilesApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$multi_userfiles_mod_req = new \Swagger\Client\Model\MultiUserfilesModReq(); // \Swagger\Client\Model\MultiUserfilesModReq | The IDs of the files to synchronize.

try {
    $apiInstance->postUserfilesSyncMultiple($multi_userfiles_mod_req);
} catch (Exception $e) {
    echo 'Exception when calling UserfilesApi->postUserfilesSyncMultiple: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **multi_userfiles_mod_req** | [**\Swagger\Client\Model\MultiUserfilesModReq**](../Model/MultiUserfilesModReq.md)| The IDs of the files to synchronize. | |

### Return type

void (empty response body)

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `postUserfilesUncompress()`

```php
postUserfilesUncompress($multi_userfiles_mod_req)
```

Uncompresses many Userfiles.

Extracts the selected Userfile archives.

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


$apiInstance = new Swagger\Client\Api\UserfilesApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$multi_userfiles_mod_req = new \Swagger\Client\Model\MultiUserfilesModReq(); // \Swagger\Client\Model\MultiUserfilesModReq | The IDs of the files to uncompress.

try {
    $apiInstance->postUserfilesUncompress($multi_userfiles_mod_req);
} catch (Exception $e) {
    echo 'Exception when calling UserfilesApi->postUserfilesUncompress: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **multi_userfiles_mod_req** | [**\Swagger\Client\Model\MultiUserfilesModReq**](../Model/MultiUserfilesModReq.md)| The IDs of the files to uncompress. | |

### Return type

void (empty response body)

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `putUserfilesId()`

```php
putUserfilesId($id, $userfile_mod_req)
```

Update information on a Userfile.

Updates a Userfile's metadata.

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


$apiInstance = new Swagger\Client\Api\UserfilesApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 56; // int | The ID number of the Userfile to update.
$userfile_mod_req = new \Swagger\Client\Model\UserfileModReq(); // \Swagger\Client\Model\UserfileModReq

try {
    $apiInstance->putUserfilesId($id, $userfile_mod_req);
} catch (Exception $e) {
    echo 'Exception when calling UserfilesApi->putUserfilesId: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **int**| The ID number of the Userfile to update. | |
| **userfile_mod_req** | [**\Swagger\Client\Model\UserfileModReq**](../Model/UserfileModReq.md)|  | |

### Return type

void (empty response body)

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)
