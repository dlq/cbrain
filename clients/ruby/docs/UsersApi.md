# CbrainClient::UsersApi

All URIs are relative to *http://localhost*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**delete_users_id**](UsersApi.md#delete_users_id) | **DELETE** /users/{id} | Deletes a CBRAIN user |
| [**get_users**](UsersApi.md#get_users) | **GET** /users | List users visible to a site manager or administrator |
| [**get_users_id**](UsersApi.md#get_users_id) | **GET** /users/{id} | Returns information about a user |
| [**patch_users_id**](UsersApi.md#patch_users_id) | **PATCH** /users/{id} | Update information about a user |
| [**post_users**](UsersApi.md#post_users) | **POST** /users | Create a new user in CBRAIN. Only available to admins. |


## delete_users_id

> delete_users_id(id)

Deletes a CBRAIN user

Deletes a CBRAIN user.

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

api_instance = CbrainClient::UsersApi.new
id = 56 # Integer | ID of user to update

begin
  # Deletes a CBRAIN user
  api_instance.delete_users_id(id)
rescue CbrainClient::ApiError => e
  puts "Error when calling UsersApi->delete_users_id: #{e}"
end
```

#### Using the delete_users_id_with_http_info variant

This returns an Array which contains the response data (`nil` in this case), status code and headers.

> <Array(nil, Integer, Hash)> delete_users_id_with_http_info(id)

```ruby
begin
  # Deletes a CBRAIN user
  data, status_code, headers = api_instance.delete_users_id_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => nil
rescue CbrainClient::ApiError => e
  puts "Error when calling UsersApi->delete_users_id_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | ID of user to update |  |

### Return type

nil (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: Not defined


## get_users

> <Array<User>> get_users(opts)

List users visible to a site manager or administrator

Lists users visible to the caller, including their permissions and group or site memberships.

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

api_instance = CbrainClient::UsersApi.new
opts = {
  page: 56, # Integer | Page number when paginating. See also the per_page parameter
  per_page: 56 # Integer | Size of each page when paginating. See also the page parameter
}

begin
  # List users visible to a site manager or administrator
  result = api_instance.get_users(opts)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling UsersApi->get_users: #{e}"
end
```

#### Using the get_users_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Array<User>>, Integer, Hash)> get_users_with_http_info(opts)

```ruby
begin
  # List users visible to a site manager or administrator
  data, status_code, headers = api_instance.get_users_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Array<User>>
rescue CbrainClient::ApiError => e
  puts "Error when calling UsersApi->get_users_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **page** | **Integer** | Page number when paginating. See also the per_page parameter | [optional] |
| **per_page** | **Integer** | Size of each page when paginating. See also the page parameter | [optional] |

### Return type

[**Array&lt;User&gt;**](User.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml


## get_users_id

> <UserWithPublicKey> get_users_id(id)

Returns information about a user

Returns the user with the given ID. Regular users can only view their own record.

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

api_instance = CbrainClient::UsersApi.new
id = 56 # Integer | ID of the user

begin
  # Returns information about a user
  result = api_instance.get_users_id(id)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling UsersApi->get_users_id: #{e}"
end
```

#### Using the get_users_id_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<UserWithPublicKey>, Integer, Hash)> get_users_id_with_http_info(id)

```ruby
begin
  # Returns information about a user
  data, status_code, headers = api_instance.get_users_id_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <UserWithPublicKey>
rescue CbrainClient::ApiError => e
  puts "Error when calling UsersApi->get_users_id_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | ID of the user |  |

### Return type

[**UserWithPublicKey**](UserWithPublicKey.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml


## patch_users_id

> <User> patch_users_id(id, user_mod_req)

Update information about a user

Updates a CBRAIN user's account information.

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

api_instance = CbrainClient::UsersApi.new
id = 56 # Integer | ID of user to update
user_mod_req = CbrainClient::UserModReq.new # UserModReq | An object representing a request for a new User

begin
  # Update information about a user
  result = api_instance.patch_users_id(id, user_mod_req)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling UsersApi->patch_users_id: #{e}"
end
```

#### Using the patch_users_id_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<User>, Integer, Hash)> patch_users_id_with_http_info(id, user_mod_req)

```ruby
begin
  # Update information about a user
  data, status_code, headers = api_instance.patch_users_id_with_http_info(id, user_mod_req)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <User>
rescue CbrainClient::ApiError => e
  puts "Error when calling UsersApi->patch_users_id_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | ID of user to update |  |
| **user_mod_req** | [**UserModReq**](UserModReq.md) | An object representing a request for a new User |  |

### Return type

[**User**](User.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: application/json, application/xml


## post_users

> <User> post_users(user_mod_req)

Create a new user in CBRAIN. Only available to admins.

Creates a CBRAIN user. Site managers can create users for their own site.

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

api_instance = CbrainClient::UsersApi.new
user_mod_req = CbrainClient::UserModReq.new # UserModReq | An object representing a request for a new User

begin
  # Create a new user in CBRAIN. Only available to admins.
  result = api_instance.post_users(user_mod_req)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling UsersApi->post_users: #{e}"
end
```

#### Using the post_users_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<User>, Integer, Hash)> post_users_with_http_info(user_mod_req)

```ruby
begin
  # Create a new user in CBRAIN. Only available to admins.
  data, status_code, headers = api_instance.post_users_with_http_info(user_mod_req)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <User>
rescue CbrainClient::ApiError => e
  puts "Error when calling UsersApi->post_users_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **user_mod_req** | [**UserModReq**](UserModReq.md) | An object representing a request for a new User |  |

### Return type

[**User**](User.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/json, multipart/form-data
- **Accept**: application/json, application/xml

