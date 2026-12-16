# CbrainClient::TasksApi

All URIs are relative to *http://localhost*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**get_tasks**](TasksApi.md#get_tasks) | **GET** /tasks | Get the list of Tasks. |
| [**get_tasks_id**](TasksApi.md#get_tasks_id) | **GET** /tasks/{id} | Get information on a Task. |
| [**post_tasks**](TasksApi.md#post_tasks) | **POST** /tasks | Create a new Task. |
| [**post_tasks_operation**](TasksApi.md#post_tasks_operation) | **POST** /tasks/operation | Control and apply operation to a set of tasks |


## get_tasks

> <Array<CbrainTask>> get_tasks(opts)

Get the list of Tasks.

Lists tasks accessible to the authenticated user.

### Examples

```ruby
require 'time'
require 'cbrain_client'
# setup authorization
CbrainClient.configure do |config|
  # Configure API key authorization: BrainPortalSessionHeader
  config.api_key['Authorization'] = 'YOUR API KEY'
  # Uncomment the following line to set a prefix for the API key, e.g. 'Bearer' (defaults to nil)
  # config.api_key_prefix['Authorization'] = 'Bearer'

  # Configure API key authorization: BrainPortalSession
  config.api_key['cbrain_api_token'] = 'YOUR API KEY'
  # Uncomment the following line to set a prefix for the API key, e.g. 'Bearer' (defaults to nil)
  # config.api_key_prefix['cbrain_api_token'] = 'Bearer'
end

api_instance = CbrainClient::TasksApi.new
opts = {
  page: 56, # Integer | Page number when paginating. See also the per_page parameter
  per_page: 56 # Integer | Size of each page when paginating. See also the page parameter
}

begin
  # Get the list of Tasks.
  result = api_instance.get_tasks(opts)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling TasksApi->get_tasks: #{e}"
end
```

#### Using the get_tasks_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Array<CbrainTask>>, Integer, Hash)> get_tasks_with_http_info(opts)

```ruby
begin
  # Get the list of Tasks.
  data, status_code, headers = api_instance.get_tasks_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Array<CbrainTask>>
rescue CbrainClient::ApiError => e
  puts "Error when calling TasksApi->get_tasks_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **page** | **Integer** | Page number when paginating. See also the per_page parameter | [optional] |
| **per_page** | **Integer** | Size of each page when paginating. See also the page parameter | [optional] |

### Return type

[**Array&lt;CbrainTask&gt;**](CbrainTask.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml


## get_tasks_id

> <CbrainTask> get_tasks_id(id)

Get information on a Task.

Returns a task's status, restartability, and results location.

### Examples

```ruby
require 'time'
require 'cbrain_client'
# setup authorization
CbrainClient.configure do |config|
  # Configure API key authorization: BrainPortalSessionHeader
  config.api_key['Authorization'] = 'YOUR API KEY'
  # Uncomment the following line to set a prefix for the API key, e.g. 'Bearer' (defaults to nil)
  # config.api_key_prefix['Authorization'] = 'Bearer'

  # Configure API key authorization: BrainPortalSession
  config.api_key['cbrain_api_token'] = 'YOUR API KEY'
  # Uncomment the following line to set a prefix for the API key, e.g. 'Bearer' (defaults to nil)
  # config.api_key_prefix['cbrain_api_token'] = 'Bearer'
end

api_instance = CbrainClient::TasksApi.new
id = 56 # Integer | The ID number of the Task to delete.

begin
  # Get information on a Task.
  result = api_instance.get_tasks_id(id)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling TasksApi->get_tasks_id: #{e}"
end
```

#### Using the get_tasks_id_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<CbrainTask>, Integer, Hash)> get_tasks_id_with_http_info(id)

```ruby
begin
  # Get information on a Task.
  data, status_code, headers = api_instance.get_tasks_id_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <CbrainTask>
rescue CbrainClient::ApiError => e
  puts "Error when calling TasksApi->get_tasks_id_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | The ID number of the Task to delete. |  |

### Return type

[**CbrainTask**](CbrainTask.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml


## post_tasks

> <Array<CbrainTask>> post_tasks(cbrain_task_mod_req)

Create a new Task.

Creates a task.

### Examples

```ruby
require 'time'
require 'cbrain_client'
# setup authorization
CbrainClient.configure do |config|
  # Configure API key authorization: BrainPortalSessionHeader
  config.api_key['Authorization'] = 'YOUR API KEY'
  # Uncomment the following line to set a prefix for the API key, e.g. 'Bearer' (defaults to nil)
  # config.api_key_prefix['Authorization'] = 'Bearer'

  # Configure API key authorization: BrainPortalSession
  config.api_key['cbrain_api_token'] = 'YOUR API KEY'
  # Uncomment the following line to set a prefix for the API key, e.g. 'Bearer' (defaults to nil)
  # config.api_key_prefix['cbrain_api_token'] = 'Bearer'
end

api_instance = CbrainClient::TasksApi.new
cbrain_task_mod_req = CbrainClient::CbrainTaskModReq.new # CbrainTaskModReq | The task to create.

begin
  # Create a new Task.
  result = api_instance.post_tasks(cbrain_task_mod_req)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling TasksApi->post_tasks: #{e}"
end
```

#### Using the post_tasks_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Array<CbrainTask>>, Integer, Hash)> post_tasks_with_http_info(cbrain_task_mod_req)

```ruby
begin
  # Create a new Task.
  data, status_code, headers = api_instance.post_tasks_with_http_info(cbrain_task_mod_req)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Array<CbrainTask>>
rescue CbrainClient::ApiError => e
  puts "Error when calling TasksApi->post_tasks_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **cbrain_task_mod_req** | [**CbrainTaskModReq**](CbrainTaskModReq.md) | The task to create. |  |

### Return type

[**Array&lt;CbrainTask&gt;**](CbrainTask.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: application/json, application/xml


## post_tasks_operation

> Object post_tasks_operation(operation, batch_task_mod_req)

Control and apply operation to a set of tasks

Applies an operation to tasks selected by task or batch ID. Supported operations include deleting and archiving tasks.

### Examples

```ruby
require 'time'
require 'cbrain_client'
# setup authorization
CbrainClient.configure do |config|
  # Configure API key authorization: BrainPortalSessionHeader
  config.api_key['Authorization'] = 'YOUR API KEY'
  # Uncomment the following line to set a prefix for the API key, e.g. 'Bearer' (defaults to nil)
  # config.api_key_prefix['Authorization'] = 'Bearer'

  # Configure API key authorization: BrainPortalSession
  config.api_key['cbrain_api_token'] = 'YOUR API KEY'
  # Uncomment the following line to set a prefix for the API key, e.g. 'Bearer' (defaults to nil)
  # config.api_key_prefix['cbrain_api_token'] = 'Bearer'
end

api_instance = CbrainClient::TasksApi.new
operation = 'delete' # String | The operation to perform on the selected tasks
batch_task_mod_req = CbrainClient::BatchTaskModReq.new # BatchTaskModReq | The IDs or batch IDs of the tasks

begin
  # Control and apply operation to a set of tasks
  result = api_instance.post_tasks_operation(operation, batch_task_mod_req)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling TasksApi->post_tasks_operation: #{e}"
end
```

#### Using the post_tasks_operation_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(Object, Integer, Hash)> post_tasks_operation_with_http_info(operation, batch_task_mod_req)

```ruby
begin
  # Control and apply operation to a set of tasks
  data, status_code, headers = api_instance.post_tasks_operation_with_http_info(operation, batch_task_mod_req)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => Object
rescue CbrainClient::ApiError => e
  puts "Error when calling TasksApi->post_tasks_operation_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **operation** | **String** | The operation to perform on the selected tasks |  |
| **batch_task_mod_req** | [**BatchTaskModReq**](BatchTaskModReq.md) | The IDs or batch IDs of the tasks |  |

### Return type

**Object**

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: application/json, application/xml

