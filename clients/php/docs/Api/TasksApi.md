# Swagger\Client\TasksApi



All URIs are relative to http://localhost, except if the operation defines another base path.

| Method | HTTP request | Description |
| ------------- | ------------- | ------------- |
| [**getTasks()**](TasksApi.md#getTasks) | **GET** /tasks | Get the list of Tasks. |
| [**getTasksId()**](TasksApi.md#getTasksId) | **GET** /tasks/{id} | Get information on a Task. |
| [**postTasks()**](TasksApi.md#postTasks) | **POST** /tasks | Create a new Task. |
| [**postTasksOperation()**](TasksApi.md#postTasksOperation) | **POST** /tasks/operation | Control and apply operation to a set of tasks |


## `getTasks()`

```php
getTasks($page, $per_page): \Swagger\Client\Model\CbrainTask[]
```

Get the list of Tasks.

Lists tasks accessible to the authenticated user.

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


$apiInstance = new Swagger\Client\Api\TasksApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$page = 56; // int | Page number when paginating. See also the per_page parameter
$per_page = 56; // int | Size of each page when paginating. See also the page parameter

try {
    $result = $apiInstance->getTasks($page, $per_page);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling TasksApi->getTasks: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **page** | **int**| Page number when paginating. See also the per_page parameter | [optional] |
| **per_page** | **int**| Size of each page when paginating. See also the page parameter | [optional] |

### Return type

[**\Swagger\Client\Model\CbrainTask[]**](../Model/CbrainTask.md)

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`, `application/xml`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `getTasksId()`

```php
getTasksId($id): \Swagger\Client\Model\CbrainTask
```

Get information on a Task.

Returns a task's status, restartability, and results location.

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


$apiInstance = new Swagger\Client\Api\TasksApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 56; // int | The ID number of the Task to delete.

try {
    $result = $apiInstance->getTasksId($id);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling TasksApi->getTasksId: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **int**| The ID number of the Task to delete. | |

### Return type

[**\Swagger\Client\Model\CbrainTask**](../Model/CbrainTask.md)

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`, `application/xml`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `postTasks()`

```php
postTasks($cbrain_task_mod_req): \Swagger\Client\Model\CbrainTask[]
```

Create a new Task.

Creates a task.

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


$apiInstance = new Swagger\Client\Api\TasksApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$cbrain_task_mod_req = new \Swagger\Client\Model\CbrainTaskModReq(); // \Swagger\Client\Model\CbrainTaskModReq | The task to create.

try {
    $result = $apiInstance->postTasks($cbrain_task_mod_req);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling TasksApi->postTasks: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **cbrain_task_mod_req** | [**\Swagger\Client\Model\CbrainTaskModReq**](../Model/CbrainTaskModReq.md)| The task to create. | |

### Return type

[**\Swagger\Client\Model\CbrainTask[]**](../Model/CbrainTask.md)

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: `application/json`, `application/xml`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `postTasksOperation()`

```php
postTasksOperation($operation, $batch_task_mod_req): object
```

Control and apply operation to a set of tasks

Applies an operation to tasks selected by task or batch ID. Supported operations include deleting and archiving tasks.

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


$apiInstance = new Swagger\Client\Api\TasksApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$operation = 'operation_example'; // string | The operation to perform on the selected tasks
$batch_task_mod_req = new \Swagger\Client\Model\BatchTaskModReq(); // \Swagger\Client\Model\BatchTaskModReq | The IDs or batch IDs of the tasks

try {
    $result = $apiInstance->postTasksOperation($operation, $batch_task_mod_req);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling TasksApi->postTasksOperation: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **operation** | **string**| The operation to perform on the selected tasks | |
| **batch_task_mod_req** | [**\Swagger\Client\Model\BatchTaskModReq**](../Model/BatchTaskModReq.md)| The IDs or batch IDs of the tasks | |

### Return type

**object**

### Authorization

[BrainPortalSessionHeader](../../README.md#BrainPortalSessionHeader), [BrainPortalSession](../../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: `application/json`, `application/xml`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)
