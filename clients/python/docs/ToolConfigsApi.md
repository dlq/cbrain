# cbrain_api.ToolConfigsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_tool_configs**](ToolConfigsApi.md#get_tool_configs) | **GET** /tool_configs | Get a list of tool versions installed.
[**get_tool_configs_id**](ToolConfigsApi.md#get_tool_configs_id) | **GET** /tool_configs/{id} | Get information about a particular tool configuration


# **get_tool_configs**
> List[ToolConfig] get_tool_configs(page=page, per_page=per_page)

Get a list of tool versions installed.

Lists installed tool configurations.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.tool_config import ToolConfig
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
    api_instance = cbrain_api.ToolConfigsApi(api_client)
    page = 56 # int | Page number when paginating. See also the per_page parameter (optional)
    per_page = 56 # int | Size of each page when paginating. See also the page parameter (optional)

    try:
        # Get a list of tool versions installed.
        api_response = api_instance.get_tool_configs(page=page, per_page=per_page)
        print("The response of ToolConfigsApi->get_tool_configs:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ToolConfigsApi->get_tool_configs: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**| Page number when paginating. See also the per_page parameter | [optional] 
 **per_page** | **int**| Size of each page when paginating. See also the page parameter | [optional] 

### Return type

[**List[ToolConfig]**](ToolConfig.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | An array of ToolConfig objects describing for each tool and execution server the available version numbers and the information about their local configuration.  |  -  |
**401** | No session created yet. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_tool_configs_id**
> ToolConfig get_tool_configs_id(id)

Get information about a particular tool configuration

Returns the configuration for a tool on a specific execution server.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.tool_config import ToolConfig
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
    api_instance = cbrain_api.ToolConfigsApi(api_client)
    id = 56 # int | the ID of the configuration

    try:
        # Get information about a particular tool configuration
        api_response = api_instance.get_tool_configs_id(id)
        print("The response of ToolConfigsApi->get_tool_configs_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ToolConfigsApi->get_tool_configs_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| the ID of the configuration | 

### Return type

[**ToolConfig**](ToolConfig.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A single ToolConfig object describing the configuration.  |  -  |
**401** | No active session |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

