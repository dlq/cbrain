# cbrain_api.UsersApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_users_id**](UsersApi.md#delete_users_id) | **DELETE** /users/{id} | Deletes a CBRAIN user
[**get_users**](UsersApi.md#get_users) | **GET** /users | List users visible to a site manager or administrator
[**get_users_id**](UsersApi.md#get_users_id) | **GET** /users/{id} | Returns information about a user
[**patch_users_id**](UsersApi.md#patch_users_id) | **PATCH** /users/{id} | Update information about a user
[**post_users**](UsersApi.md#post_users) | **POST** /users | Create a new user in CBRAIN. Only available to admins.


# **delete_users_id**
> delete_users_id(id)

Deletes a CBRAIN user

Deletes a CBRAIN user.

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
    api_instance = cbrain_api.UsersApi(api_client)
    id = 56 # int | ID of user to update

    try:
        # Deletes a CBRAIN user
        api_instance.delete_users_id(id)
    except Exception as e:
        print("Exception when calling UsersApi->delete_users_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| ID of user to update | 

### Return type

void (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | User successfully deleted |  -  |
**401** | Not authorized to delete this user. |  -  |
**404** | User not found with the specified ID |  -  |
**409** | User cannot be deleted, as it has resources allocated to them. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_users**
> List[User] get_users(page=page, per_page=per_page)

List users visible to a site manager or administrator

Lists users visible to the caller, including their permissions and group or site memberships.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.user import User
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
    api_instance = cbrain_api.UsersApi(api_client)
    page = 56 # int | Page number when paginating. See also the per_page parameter (optional)
    per_page = 56 # int | Size of each page when paginating. See also the page parameter (optional)

    try:
        # List users visible to a site manager or administrator
        api_response = api_instance.get_users(page=page, per_page=per_page)
        print("The response of UsersApi->get_users:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UsersApi->get_users: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**| Page number when paginating. See also the per_page parameter | [optional] 
 **per_page** | **int**| Size of each page when paginating. See also the page parameter | [optional] 

### Return type

[**List[User]**](User.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A list of all the users in CBRAIN. |  -  |
**401** | An active session with a manager role is required |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_users_id**
> UserWithPublicKey get_users_id(id)

Returns information about a user

Returns the user with the given ID. Regular users can only view their own record.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.user_with_public_key import UserWithPublicKey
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
    api_instance = cbrain_api.UsersApi(api_client)
    id = 56 # int | ID of the user

    try:
        # Returns information about a user
        api_response = api_instance.get_users_id(id)
        print("The response of UsersApi->get_users_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UsersApi->get_users_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| ID of the user | 

### Return type

[**UserWithPublicKey**](UserWithPublicKey.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | An object with the CBRAIN user information |  -  |
**404** | User not found with the specified ID |  -  |
**401** | No active session |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **patch_users_id**
> User patch_users_id(id, user_mod_req)

Update information about a user

Updates a CBRAIN user's account information.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.user import User
from cbrain_api.models.user_mod_req import UserModReq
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
    api_instance = cbrain_api.UsersApi(api_client)
    id = 56 # int | ID of user to update
    user_mod_req = cbrain_api.UserModReq() # UserModReq | An object representing a request for a new User

    try:
        # Update information about a user
        api_response = api_instance.patch_users_id(id, user_mod_req)
        print("The response of UsersApi->patch_users_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UsersApi->patch_users_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| ID of user to update | 
 **user_mod_req** | [**UserModReq**](UserModReq.md)| An object representing a request for a new User | 

### Return type

[**User**](User.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | An object with the CBRAIN user information |  -  |
**400** | User does not exist |  -  |
**422** | Attributes are invalid |  -  |
**401** | No active session |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_users**
> User post_users(user_mod_req)

Create a new user in CBRAIN. Only available to admins.

Creates a CBRAIN user. Site managers can create users for their own site.

### Example

* Api Key Authentication (BrainPortalSessionHeader):
* Api Key Authentication (BrainPortalSession):

```python
import cbrain_api
from cbrain_api.models.user import User
from cbrain_api.models.user_mod_req import UserModReq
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
    api_instance = cbrain_api.UsersApi(api_client)
    user_mod_req = cbrain_api.UserModReq() # UserModReq | An object representing a request for a new User

    try:
        # Create a new user in CBRAIN. Only available to admins.
        api_response = api_instance.post_users(user_mod_req)
        print("The response of UsersApi->post_users:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UsersApi->post_users: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **user_mod_req** | [**UserModReq**](UserModReq.md)| An object representing a request for a new User | 

### Return type

[**User**](User.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

 - **Content-Type**: application/json, multipart/form-data
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | User created successfully |  -  |
**422** | Attributes are invalid, or user already exists |  -  |
**401** | No active session |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

