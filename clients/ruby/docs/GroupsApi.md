# CbrainClient::GroupsApi

All URIs are relative to *http://localhost*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**delete_groups_id**](GroupsApi.md#delete_groups_id) | **DELETE** /groups/{id} | Deletes a Group (project). |
| [**get_groups**](GroupsApi.md#get_groups) | **GET** /groups | Get a list of the Groups (projects) available to the current user. |
| [**get_groups_id**](GroupsApi.md#get_groups_id) | **GET** /groups/{id} | Get information on a Group (project). |
| [**post_groups**](GroupsApi.md#post_groups) | **POST** /groups | Creates a new Group. |
| [**put_groups_id**](GroupsApi.md#put_groups_id) | **PUT** /groups/{id} | Update the properties of a Group (project). |


## delete_groups_id

> delete_groups_id(id)

Deletes a Group (project).

Deletes a project group that has no associated Userfiles.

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

api_instance = CbrainClient::GroupsApi.new
id = 56 # Integer | ID of the Group to delete.

begin
  # Deletes a Group (project).
  api_instance.delete_groups_id(id)
rescue CbrainClient::ApiError => e
  puts "Error when calling GroupsApi->delete_groups_id: #{e}"
end
```

#### Using the delete_groups_id_with_http_info variant

This returns an Array which contains the response data (`nil` in this case), status code and headers.

> <Array(nil, Integer, Hash)> delete_groups_id_with_http_info(id)

```ruby
begin
  # Deletes a Group (project).
  data, status_code, headers = api_instance.delete_groups_id_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => nil
rescue CbrainClient::ApiError => e
  puts "Error when calling GroupsApi->delete_groups_id_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | ID of the Group to delete. |  |

### Return type

nil (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: Not defined


## get_groups

> <Array<Group>> get_groups(opts)

Get a list of the Groups (projects) available to the current user.

Lists project groups accessible to the authenticated user.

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

api_instance = CbrainClient::GroupsApi.new
opts = {
  page: 56, # Integer | Page number when paginating. See also the per_page parameter
  per_page: 56 # Integer | Size of each page when paginating. See also the page parameter
}

begin
  # Get a list of the Groups (projects) available to the current user.
  result = api_instance.get_groups(opts)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling GroupsApi->get_groups: #{e}"
end
```

#### Using the get_groups_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Array<Group>>, Integer, Hash)> get_groups_with_http_info(opts)

```ruby
begin
  # Get a list of the Groups (projects) available to the current user.
  data, status_code, headers = api_instance.get_groups_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Array<Group>>
rescue CbrainClient::ApiError => e
  puts "Error when calling GroupsApi->get_groups_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **page** | **Integer** | Page number when paginating. See also the per_page parameter | [optional] |
| **per_page** | **Integer** | Size of each page when paginating. See also the page parameter | [optional] |

### Return type

[**Array&lt;Group&gt;**](Group.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml


## get_groups_id

> <Group> get_groups_id(id)

Get information on a Group (project).

Returns the project group's members, site ID, and visibility to regular users.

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

api_instance = CbrainClient::GroupsApi.new
id = 56 # Integer | ID of the Group to get information on.

begin
  # Get information on a Group (project).
  result = api_instance.get_groups_id(id)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling GroupsApi->get_groups_id: #{e}"
end
```

#### Using the get_groups_id_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Group>, Integer, Hash)> get_groups_id_with_http_info(id)

```ruby
begin
  # Get information on a Group (project).
  data, status_code, headers = api_instance.get_groups_id_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Group>
rescue CbrainClient::ApiError => e
  puts "Error when calling GroupsApi->get_groups_id_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | ID of the Group to get information on. |  |

### Return type

[**Group**](Group.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml


## post_groups

> <Group> post_groups(group_mod_req)

Creates a new Group.

Creates a project group for organizing files and tasks.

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

api_instance = CbrainClient::GroupsApi.new
group_mod_req = CbrainClient::GroupModReq.new # GroupModReq | An object describing the group to create

begin
  # Creates a new Group.
  result = api_instance.post_groups(group_mod_req)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling GroupsApi->post_groups: #{e}"
end
```

#### Using the post_groups_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Group>, Integer, Hash)> post_groups_with_http_info(group_mod_req)

```ruby
begin
  # Creates a new Group.
  data, status_code, headers = api_instance.post_groups_with_http_info(group_mod_req)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Group>
rescue CbrainClient::ApiError => e
  puts "Error when calling GroupsApi->post_groups_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **group_mod_req** | [**GroupModReq**](GroupModReq.md) | An object describing the group to create |  |

### Return type

[**Group**](Group.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: application/json, application/xml


## put_groups_id

> put_groups_id(id, opts)

Update the properties of a Group (project).

Updates the project group's membership, site, or visibility to regular users.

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

api_instance = CbrainClient::GroupsApi.new
id = 56 # Integer | ID of the Group
opts = {
  group: CbrainClient::GroupModReqGroup.new # GroupModReqGroup | 
}

begin
  # Update the properties of a Group (project).
  api_instance.put_groups_id(id, opts)
rescue CbrainClient::ApiError => e
  puts "Error when calling GroupsApi->put_groups_id: #{e}"
end
```

#### Using the put_groups_id_with_http_info variant

This returns an Array which contains the response data (`nil` in this case), status code and headers.

> <Array(nil, Integer, Hash)> put_groups_id_with_http_info(id, opts)

```ruby
begin
  # Update the properties of a Group (project).
  data, status_code, headers = api_instance.put_groups_id_with_http_info(id, opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => nil
rescue CbrainClient::ApiError => e
  puts "Error when calling GroupsApi->put_groups_id_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | ID of the Group |  |
| **group** | [**GroupModReqGroup**](GroupModReqGroup.md) |  | [optional] |

### Return type

nil (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/x-www-form-urlencoded
- **Accept**: Not defined

