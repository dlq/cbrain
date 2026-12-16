# cbrain_api.DataProvidersApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_data_providers**](DataProvidersApi.md#get_data_providers) | **GET** /data_providers | Get a list of the Data Providers available to the current user.
[**get_data_providers_id**](DataProvidersApi.md#get_data_providers_id) | **GET** /data_providers/{id} | Get information on a particular Data Provider.
[**get_data_providers_id_browse**](DataProvidersApi.md#get_data_providers_id_browse) | **GET** /data_providers/{id}/browse | List the files on a Data Provider.
[**get_data_providers_id_is_alive**](DataProvidersApi.md#get_data_providers_id_is_alive) | **GET** /data_providers/{id}/is_alive | Pings a Data Provider to check if it is running.
[**post_data_providers_id_delete**](DataProvidersApi.md#post_data_providers_id_delete) | **POST** /data_providers/{id}/delete | Deletes unregistered files from a CBRAIN Data provider.
[**post_data_providers_id_register**](DataProvidersApi.md#post_data_providers_id_register) | **POST** /data_providers/{id}/register | Registers a file as a Userfile in CBRAIN.
[**post_data_providers_id_unregister**](DataProvidersApi.md#post_data_providers_id_unregister) | **POST** /data_providers/{id}/unregister | Unregisters files as Userfile in CBRAIN.


# **get_data_providers**
> List[DataProvider] get_data_providers(page=page, per_page=per_page)

Get a list of the Data Providers available to the current user.

Lists data providers accessible to the authenticated user.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.data_provider import DataProvider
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
    api_instance = cbrain_api.DataProvidersApi(api_client)
    page = 56 # int | Page number when paginating. See also the per_page parameter (optional)
    per_page = 56 # int | Size of each page when paginating. See also the page parameter (optional)

    try:
        # Get a list of the Data Providers available to the current user.
        api_response = api_instance.get_data_providers(page=page, per_page=per_page)
        print("The response of DataProvidersApi->get_data_providers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DataProvidersApi->get_data_providers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**| Page number when paginating. See also the per_page parameter | [optional] 
 **per_page** | **int**| Size of each page when paginating. See also the page parameter | [optional] 

### Return type

[**List[DataProvider]**](DataProvider.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | An array of Data Provider objects describing servers that store data.  |  -  |
**401** | No session created yet. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_data_providers_id**
> DataProvider get_data_providers_id(id)

Get information on a particular Data Provider.

Returns the data provider with the given ID.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.data_provider import DataProvider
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
    api_instance = cbrain_api.DataProvidersApi(api_client)
    id = 56 # int | ID of the Data Provider to get information on.

    try:
        # Get information on a particular Data Provider.
        api_response = api_instance.get_data_providers_id(id)
        print("The response of DataProvidersApi->get_data_providers_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DataProvidersApi->get_data_providers_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| ID of the Data Provider to get information on. | 

### Return type

[**DataProvider**](DataProvider.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A Data Provider object.  |  -  |
**401** | No session created yet. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_data_providers_id_browse**
> List[FileInfo] get_data_providers_id_browse(id)

List the files on a Data Provider.

Lists files on the data provider, including unregistered files and accessible Userfiles.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.file_info import FileInfo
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
    api_instance = cbrain_api.DataProvidersApi(api_client)
    id = 56 # int | The ID of the Data Provider to browse.

    try:
        # List the files on a Data Provider.
        api_response = api_instance.get_data_providers_id_browse(id)
        print("The response of DataProvidersApi->get_data_providers_id_browse:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DataProvidersApi->get_data_providers_id_browse: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The ID of the Data Provider to browse. | 

### Return type

[**List[FileInfo]**](FileInfo.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A list of files present in the Data Provider, with their associated registration status, FileType, and other information.  |  -  |
**401** | No session created yet. |  -  |
**403** | Data Provider is not browsable. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_data_providers_id_is_alive**
> str get_data_providers_id_is_alive(id)

Pings a Data Provider to check if it is running.

Checks whether the data provider is reachable.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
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
    api_instance = cbrain_api.DataProvidersApi(api_client)
    id = 56 # int | The ID of the Data Provider to query.

    try:
        # Pings a Data Provider to check if it is running.
        api_response = api_instance.get_data_providers_id_is_alive(id)
        print("The response of DataProvidersApi->get_data_providers_id_is_alive:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DataProvidersApi->get_data_providers_id_is_alive: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The ID of the Data Provider to query. | 

### Return type

**str**

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns \&quot;true\&quot; or \&quot;false\&quot;. |  -  |
**401** | No active session |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_data_providers_id_delete**
> RegistrationInfo post_data_providers_id_delete(id, multi_registration_mod_req)

Deletes unregistered files from a CBRAIN Data provider.

Deletes unregistered files from the data provider.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.multi_registration_mod_req import MultiRegistrationModReq
from cbrain_api.models.registration_info import RegistrationInfo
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
    api_instance = cbrain_api.DataProvidersApi(api_client)
    id = 56 # int | The ID of the Data Provider to delete files from.
    multi_registration_mod_req = cbrain_api.MultiRegistrationModReq() # MultiRegistrationModReq | Arrays containing the files to delete.

    try:
        # Deletes unregistered files from a CBRAIN Data provider.
        api_response = api_instance.post_data_providers_id_delete(id, multi_registration_mod_req)
        print("The response of DataProvidersApi->post_data_providers_id_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DataProvidersApi->post_data_providers_id_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The ID of the Data Provider to delete files from. | 
 **multi_registration_mod_req** | [**MultiRegistrationModReq**](MultiRegistrationModReq.md)| Arrays containing the files to delete. | 

### Return type

[**RegistrationInfo**](RegistrationInfo.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successfully launched the operation in the background to delete files. |  -  |
**401** | No session created yet. |  -  |
**403** | You cannot delete files from this provider. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_data_providers_id_register**
> RegistrationInfo post_data_providers_id_register(id, multi_registration_mod_req)

Registers a file as a Userfile in CBRAIN.

Registers files already uploaded to the data provider as Userfiles. Specify each file's type and optionally copy or move the registered files to another provider.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.multi_registration_mod_req import MultiRegistrationModReq
from cbrain_api.models.registration_info import RegistrationInfo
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
    api_instance = cbrain_api.DataProvidersApi(api_client)
    id = 56 # int | The ID of the Data Provider to register files on.
    multi_registration_mod_req = cbrain_api.MultiRegistrationModReq() # MultiRegistrationModReq | Arrays containing the filenames and types to register.

    try:
        # Registers a file as a Userfile in CBRAIN.
        api_response = api_instance.post_data_providers_id_register(id, multi_registration_mod_req)
        print("The response of DataProvidersApi->post_data_providers_id_register:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DataProvidersApi->post_data_providers_id_register: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The ID of the Data Provider to register files on. | 
 **multi_registration_mod_req** | [**MultiRegistrationModReq**](MultiRegistrationModReq.md)| Arrays containing the filenames and types to register. | 

### Return type

[**RegistrationInfo**](RegistrationInfo.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Files were successfully registered. |  -  |
**401** | No session created yet. |  -  |
**403** | The current user does not have access to register files. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_data_providers_id_unregister**
> RegistrationInfo post_data_providers_id_unregister(id, multi_registration_mod_req)

Unregisters files as Userfile in CBRAIN.

Removes Userfile records from CBRAIN and leaves their files on the data provider.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.multi_registration_mod_req import MultiRegistrationModReq
from cbrain_api.models.registration_info import RegistrationInfo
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
    api_instance = cbrain_api.DataProvidersApi(api_client)
    id = 56 # int | The ID of the Data Provider to unregister files from.
    multi_registration_mod_req = cbrain_api.MultiRegistrationModReq() # MultiRegistrationModReq | Arrays containing the filenames to unregister.

    try:
        # Unregisters files as Userfile in CBRAIN.
        api_response = api_instance.post_data_providers_id_unregister(id, multi_registration_mod_req)
        print("The response of DataProvidersApi->post_data_providers_id_unregister:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DataProvidersApi->post_data_providers_id_unregister: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The ID of the Data Provider to unregister files from. | 
 **multi_registration_mod_req** | [**MultiRegistrationModReq**](MultiRegistrationModReq.md)| Arrays containing the filenames to unregister. | 

### Return type

[**RegistrationInfo**](RegistrationInfo.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Files were successfully unregistered.  |  -  |
**401** | No session created yet. |  -  |
**403** | The current user does not have access to unregister files. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

