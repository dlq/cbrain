# cbrain_api.TasksApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_tasks**](TasksApi.md#get_tasks) | **GET** /tasks | Get the list of Tasks.
[**get_tasks_id**](TasksApi.md#get_tasks_id) | **GET** /tasks/{id} | Get information on a Task.
[**post_tasks**](TasksApi.md#post_tasks) | **POST** /tasks | Create a new Task.
[**post_tasks_operation**](TasksApi.md#post_tasks_operation) | **POST** /tasks/operation | Control and apply operation to a set of tasks


# **get_tasks**
> List[CbrainTask] get_tasks(page=page, per_page=per_page)

Get the list of Tasks.

Lists tasks accessible to the authenticated user.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.cbrain_task import CbrainTask
from cbrain_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = cbrain_api.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: BrainPortalSessionHeader
configuration.api_key['BrainPortalSessionHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['BrainPortalSessionHeader'] = 'Bearer'

# Configure API key authorization: BrainPortalSession
configuration.api_key['BrainPortalSession'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['BrainPortalSession'] = 'Bearer'

# Enter a context with an instance of the API client
with cbrain_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = cbrain_api.TasksApi(api_client)
    page = 56 # int | Page number when paginating. See also the per_page parameter (optional)
    per_page = 56 # int | Size of each page when paginating. See also the page parameter (optional)

    try:
        # Get the list of Tasks.
        api_response = api_instance.get_tasks(page=page, per_page=per_page)
        print("The response of TasksApi->get_tasks:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TasksApi->get_tasks: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**| Page number when paginating. See also the per_page parameter | [optional] 
 **per_page** | **int**| Size of each page when paginating. See also the page parameter | [optional] 

### Return type

[**List[CbrainTask]**](CbrainTask.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | List of all accessible Tasks. |  -  |
**401** | No Session created yet. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_tasks_id**
> CbrainTask get_tasks_id(id)

Get information on a Task.

Returns a task's status, restartability, and results location.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.cbrain_task import CbrainTask
from cbrain_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = cbrain_api.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: BrainPortalSessionHeader
configuration.api_key['BrainPortalSessionHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['BrainPortalSessionHeader'] = 'Bearer'

# Configure API key authorization: BrainPortalSession
configuration.api_key['BrainPortalSession'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['BrainPortalSession'] = 'Bearer'

# Enter a context with an instance of the API client
with cbrain_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = cbrain_api.TasksApi(api_client)
    id = 56 # int | The ID number of the Task to delete.

    try:
        # Get information on a Task.
        api_response = api_instance.get_tasks_id(id)
        print("The response of TasksApi->get_tasks_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TasksApi->get_tasks_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The ID number of the Task to delete. | 

### Return type

[**CbrainTask**](CbrainTask.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Information about a Task. |  -  |
**401** | No Session created yet. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_tasks**
> List[CbrainTask] post_tasks(cbrain_task_mod_req)

Create a new Task.

Creates a task.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.cbrain_task import CbrainTask
from cbrain_api.models.cbrain_task_mod_req import CbrainTaskModReq
from cbrain_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = cbrain_api.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: BrainPortalSessionHeader
configuration.api_key['BrainPortalSessionHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['BrainPortalSessionHeader'] = 'Bearer'

# Configure API key authorization: BrainPortalSession
configuration.api_key['BrainPortalSession'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['BrainPortalSession'] = 'Bearer'

# Enter a context with an instance of the API client
with cbrain_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = cbrain_api.TasksApi(api_client)
    cbrain_task_mod_req = cbrain_api.CbrainTaskModReq() # CbrainTaskModReq | The task to create.

    try:
        # Create a new Task.
        api_response = api_instance.post_tasks(cbrain_task_mod_req)
        print("The response of TasksApi->post_tasks:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TasksApi->post_tasks: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cbrain_task_mod_req** | [**CbrainTaskModReq**](CbrainTaskModReq.md)| The task to create. | 

### Return type

[**List[CbrainTask]**](CbrainTask.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Task created successfully. |  -  |
**401** | No Session created yet. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_tasks_operation**
> object post_tasks_operation(operation, batch_task_mod_req)

Control and apply operation to a set of tasks

Applies an operation to tasks selected by task or batch ID. Supported operations include deleting and archiving tasks.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.batch_task_mod_req import BatchTaskModReq
from cbrain_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = cbrain_api.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: BrainPortalSessionHeader
configuration.api_key['BrainPortalSessionHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['BrainPortalSessionHeader'] = 'Bearer'

# Configure API key authorization: BrainPortalSession
configuration.api_key['BrainPortalSession'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['BrainPortalSession'] = 'Bearer'

# Enter a context with an instance of the API client
with cbrain_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = cbrain_api.TasksApi(api_client)
    operation = 'operation_example' # str | The operation to perform on the selected tasks
    batch_task_mod_req = cbrain_api.BatchTaskModReq() # BatchTaskModReq | The IDs or batch IDs of the tasks

    try:
        # Control and apply operation to a set of tasks
        api_response = api_instance.post_tasks_operation(operation, batch_task_mod_req)
        print("The response of TasksApi->post_tasks_operation:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TasksApi->post_tasks_operation: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **operation** | **str**| The operation to perform on the selected tasks | 
 **batch_task_mod_req** | [**BatchTaskModReq**](BatchTaskModReq.md)| The IDs or batch IDs of the tasks | 

### Return type

**object**

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A short JSON structure with counts |  -  |
**401** | No session reated yet |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

