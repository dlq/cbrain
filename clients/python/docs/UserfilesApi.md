# cbrain_api.UserfilesApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_userfiles_delete_files**](UserfilesApi.md#delete_userfiles_delete_files) | **DELETE** /userfiles/delete_files | Delete several files that have been registered as Userfiles
[**get_userfiles**](UserfilesApi.md#get_userfiles) | **GET** /userfiles | List of the Userfiles accessible to the current user.
[**get_userfiles_id**](UserfilesApi.md#get_userfiles_id) | **GET** /userfiles/{id} | Get information on a Userfile.
[**get_userfiles_id_content**](UserfilesApi.md#get_userfiles_id_content) | **GET** /userfiles/{id}/content | Get the content of a Userfile
[**post_userfiles**](UserfilesApi.md#post_userfiles) | **POST** /userfiles | Creates a new Userfile and upload its content.
[**post_userfiles_change_provider**](UserfilesApi.md#post_userfiles_change_provider) | **POST** /userfiles/change_provider | Moves the Userfiles from their current Data Provider to a new one.
[**post_userfiles_compress**](UserfilesApi.md#post_userfiles_compress) | **POST** /userfiles/compress | Compresses many Userfiles each into their own GZIP archive.
[**post_userfiles_download**](UserfilesApi.md#post_userfiles_download) | **POST** /userfiles/download | Download several files
[**post_userfiles_sync_multiple**](UserfilesApi.md#post_userfiles_sync_multiple) | **POST** /userfiles/sync_multiple | Syncs Userfiles to the local Data Providers cache.
[**post_userfiles_uncompress**](UserfilesApi.md#post_userfiles_uncompress) | **POST** /userfiles/uncompress | Uncompresses many Userfiles.
[**put_userfiles_id**](UserfilesApi.md#put_userfiles_id) | **PUT** /userfiles/{id} | Update information on a Userfile.


# **delete_userfiles_delete_files**
> delete_userfiles_delete_files(multi_userfiles_mod_req)

Delete several files that have been registered as Userfiles

Queues deletion of the selected Userfiles.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.multi_userfiles_mod_req import MultiUserfilesModReq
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
    api_instance = cbrain_api.UserfilesApi(api_client)
    multi_userfiles_mod_req = cbrain_api.MultiUserfilesModReq() # MultiUserfilesModReq | The IDs of the files to destroy.

    try:
        # Delete several files that have been registered as Userfiles
        api_instance.delete_userfiles_delete_files(multi_userfiles_mod_req)
    except Exception as e:
        print("Exception when calling UserfilesApi->delete_userfiles_delete_files: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **multi_userfiles_mod_req** | [**MultiUserfilesModReq**](MultiUserfilesModReq.md)| The IDs of the files to destroy. | 

### Return type

void (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Indicates that the files are being deleted. |  -  |
**401** | No active session |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_userfiles**
> List[Userfile] get_userfiles(page=page, per_page=per_page)

List of the Userfiles accessible to the current user.

Lists Userfiles accessible to the authenticated user.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.userfile import Userfile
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
    api_instance = cbrain_api.UserfilesApi(api_client)
    page = 56 # int | Page number when paginating. See also the per_page parameter (optional)
    per_page = 56 # int | Size of each page when paginating. See also the page parameter (optional)

    try:
        # List of the Userfiles accessible to the current user.
        api_response = api_instance.get_userfiles(page=page, per_page=per_page)
        print("The response of UserfilesApi->get_userfiles:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UserfilesApi->get_userfiles: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**| Page number when paginating. See also the per_page parameter | [optional] 
 **per_page** | **int**| Size of each page when paginating. See also the page parameter | [optional] 

### Return type

[**List[Userfile]**](Userfile.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | List of accessible Userfiles. |  -  |
**401** | No Session created yet. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_userfiles_id**
> Userfile get_userfiles_id(id)

Get information on a Userfile.

Returns a Userfile's owner, project, description, storage location, and sync status.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.userfile import Userfile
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
    api_instance = cbrain_api.UserfilesApi(api_client)
    id = 56 # int | The ID number of the Userfile to get information on.

    try:
        # Get information on a Userfile.
        api_response = api_instance.get_userfiles_id(id)
        print("The response of UserfilesApi->get_userfiles_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UserfilesApi->get_userfiles_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The ID number of the Userfile to get information on. | 

### Return type

[**Userfile**](Userfile.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the information about the Userfile. |  -  |
**401** | No active session |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_userfiles_id_content**
> bytearray get_userfiles_id_content(id)

Get the content of a Userfile

Downloads the contents of a Userfile.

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
    api_instance = cbrain_api.UserfilesApi(api_client)
    id = 56 # int | The ID number of the Userfile to download

    try:
        # Get the content of a Userfile
        api_response = api_instance.get_userfiles_id_content(id)
        print("The response of UserfilesApi->get_userfiles_id_content:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UserfilesApi->get_userfiles_id_content: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The ID number of the Userfile to download | 

### Return type

**bytearray**

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/*, text/*

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The contents of the file |  -  |
**403** | Forbidden |  -  |
**401** | No active session |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_userfiles**
> object post_userfiles(upload_file, data_provider_id, userfile_group_id, file_type, do_extract=do_extract, up_ex_mode=up_ex_mode)

Creates a new Userfile and upload its content.

Registers an uploaded file as a Userfile owned by the authenticated user.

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
    api_instance = cbrain_api.UserfilesApi(api_client)
    upload_file = None # bytearray | File content to upload to CBRAIN
    data_provider_id = 56 # int | The ID of the Data Provider to upload the file to.
    userfile_group_id = 56 # int | ID of the group that will have access to the Userfile
    file_type = 'SingleFile' # str | The type of the file (default to 'SingleFile')
    do_extract = 'do_extract_example' # str | set to the string 'on' to indicate that the uploaded content is a tar.gz or .zip archive that need to be extracted. See also the parameter _up_ex_mode (optional)
    up_ex_mode = 'up_ex_mode_example' # str | if '_do_extract' is set to 'on', set this to 'collection' to create a single collection, or 'multiple' to create one file per entry in the uploaded content (optional)

    try:
        # Creates a new Userfile and upload its content.
        api_response = api_instance.post_userfiles(upload_file, data_provider_id, userfile_group_id, file_type, do_extract=do_extract, up_ex_mode=up_ex_mode)
        print("The response of UserfilesApi->post_userfiles:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UserfilesApi->post_userfiles: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **upload_file** | **bytearray**| File content to upload to CBRAIN | 
 **data_provider_id** | **int**| The ID of the Data Provider to upload the file to. | 
 **userfile_group_id** | **int**| ID of the group that will have access to the Userfile | 
 **file_type** | **str**| The type of the file | [default to &#39;SingleFile&#39;]
 **do_extract** | **str**| set to the string &#39;on&#39; to indicate that the uploaded content is a tar.gz or .zip archive that need to be extracted. See also the parameter _up_ex_mode | [optional] 
 **up_ex_mode** | **str**| if &#39;_do_extract&#39; is set to &#39;on&#39;, set this to &#39;collection&#39; to create a single collection, or &#39;multiple&#39; to create one file per entry in the uploaded content | [optional] 

### Return type

**object**

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Userfile successfully created. |  -  |
**401** | No Session created yet. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_userfiles_change_provider**
> post_userfiles_change_provider(multi_userfiles_mod_req)

Moves the Userfiles from their current Data Provider to a new one.

Queues a copy or move of the selected Userfiles to another data provider.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.multi_userfiles_mod_req import MultiUserfilesModReq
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
    api_instance = cbrain_api.UserfilesApi(api_client)
    multi_userfiles_mod_req = cbrain_api.MultiUserfilesModReq() # MultiUserfilesModReq | The IDs of the files to move.

    try:
        # Moves the Userfiles from their current Data Provider to a new one.
        api_instance.post_userfiles_change_provider(multi_userfiles_mod_req)
    except Exception as e:
        print("Exception when calling UserfilesApi->post_userfiles_change_provider: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **multi_userfiles_mod_req** | [**MultiUserfilesModReq**](MultiUserfilesModReq.md)| The IDs of the files to move. | 

### Return type

void (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Indicates that the files are being moved or copied in the background. |  -  |
**401** | No active session |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_userfiles_compress**
> post_userfiles_compress(multi_userfiles_mod_req)

Compresses many Userfiles each into their own GZIP archive.

Compresses each selected Userfile into its own gzip archive.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.multi_userfiles_mod_req import MultiUserfilesModReq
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
    api_instance = cbrain_api.UserfilesApi(api_client)
    multi_userfiles_mod_req = cbrain_api.MultiUserfilesModReq() # MultiUserfilesModReq | The IDs of the files to compress.

    try:
        # Compresses many Userfiles each into their own GZIP archive.
        api_instance.post_userfiles_compress(multi_userfiles_mod_req)
    except Exception as e:
        print("Exception when calling UserfilesApi->post_userfiles_compress: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **multi_userfiles_mod_req** | [**MultiUserfilesModReq**](MultiUserfilesModReq.md)| The IDs of the files to compress. | 

### Return type

void (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Indicates that the compression is starting in the background. |  -  |
**401** | No active session |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_userfiles_download**
> bytearray post_userfiles_download(multi_userfiles_mod_req)

Download several files

Downloads one Userfile directly or bundles several into a tar.gz archive.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.multi_userfiles_mod_req import MultiUserfilesModReq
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
    api_instance = cbrain_api.UserfilesApi(api_client)
    multi_userfiles_mod_req = cbrain_api.MultiUserfilesModReq() # MultiUserfilesModReq | The IDs of the files to be downloaded. If more than one file is specified, they will be zipped into a gzip archive.

    try:
        # Download several files
        api_response = api_instance.post_userfiles_download(multi_userfiles_mod_req)
        print("The response of UserfilesApi->post_userfiles_download:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UserfilesApi->post_userfiles_download: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **multi_userfiles_mod_req** | [**MultiUserfilesModReq**](MultiUserfilesModReq.md)| The IDs of the files to be downloaded. If more than one file is specified, they will be zipped into a gzip archive. | 

### Return type

**bytearray**

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/*, text/*

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Indicates that the files are being compressed and downloaded. |  -  |
**403** | Forbidden |  -  |
**401** | No active session |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_userfiles_sync_multiple**
> post_userfiles_sync_multiple(multi_userfiles_mod_req)

Syncs Userfiles to the local Data Providers cache.

Synchronizes selected Userfiles with the local cache. Run this explicitly when a file changes outside CBRAIN.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.multi_userfiles_mod_req import MultiUserfilesModReq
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
    api_instance = cbrain_api.UserfilesApi(api_client)
    multi_userfiles_mod_req = cbrain_api.MultiUserfilesModReq() # MultiUserfilesModReq | The IDs of the files to synchronize.

    try:
        # Syncs Userfiles to the local Data Providers cache.
        api_instance.post_userfiles_sync_multiple(multi_userfiles_mod_req)
    except Exception as e:
        print("Exception when calling UserfilesApi->post_userfiles_sync_multiple: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **multi_userfiles_mod_req** | [**MultiUserfilesModReq**](MultiUserfilesModReq.md)| The IDs of the files to synchronize. | 

### Return type

void (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Indicates that synchronization is starting in the background |  -  |
**401** | No active session |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_userfiles_uncompress**
> post_userfiles_uncompress(multi_userfiles_mod_req)

Uncompresses many Userfiles.

Extracts the selected Userfile archives.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.multi_userfiles_mod_req import MultiUserfilesModReq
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
    api_instance = cbrain_api.UserfilesApi(api_client)
    multi_userfiles_mod_req = cbrain_api.MultiUserfilesModReq() # MultiUserfilesModReq | The IDs of the files to uncompress.

    try:
        # Uncompresses many Userfiles.
        api_instance.post_userfiles_uncompress(multi_userfiles_mod_req)
    except Exception as e:
        print("Exception when calling UserfilesApi->post_userfiles_uncompress: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **multi_userfiles_mod_req** | [**MultiUserfilesModReq**](MultiUserfilesModReq.md)| The IDs of the files to uncompress. | 

### Return type

void (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Indicates that files are being uncompressed in the background. |  -  |
**401** | No active session |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_userfiles_id**
> put_userfiles_id(id, userfile_mod_req)

Update information on a Userfile.

Updates a Userfile's metadata.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.userfile_mod_req import UserfileModReq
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
    api_instance = cbrain_api.UserfilesApi(api_client)
    id = 56 # int | The ID number of the Userfile to update.
    userfile_mod_req = cbrain_api.UserfileModReq() # UserfileModReq | 

    try:
        # Update information on a Userfile.
        api_instance.put_userfiles_id(id, userfile_mod_req)
    except Exception as e:
        print("Exception when calling UserfilesApi->put_userfiles_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The ID number of the Userfile to update. | 
 **userfile_mod_req** | [**UserfileModReq**](UserfileModReq.md)|  | 

### Return type

void (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Userfile updated successfully. |  -  |
**401** | No session created yet. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

