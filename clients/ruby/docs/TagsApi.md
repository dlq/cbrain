# CbrainClient::TagsApi

All URIs are relative to *http://localhost*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**create_tag**](TagsApi.md#create_tag) | **POST** /tags | Create a tag |
| [**delete_tag**](TagsApi.md#delete_tag) | **DELETE** /tags/{id} | Delete a tag |
| [**get_tag**](TagsApi.md#get_tag) | **GET** /tags/{id} | Get a tag by ID |
| [**list_tags**](TagsApi.md#list_tags) | **GET** /tags | List tags |
| [**update_tag_patch**](TagsApi.md#update_tag_patch) | **PATCH** /tags/{id} | Update a tag |
| [**update_tag_put**](TagsApi.md#update_tag_put) | **PUT** /tags/{id} | Update a tag |


## create_tag

> <Tag> create_tag(create_tag_request)

Create a tag

Creates a tag using a `tag` object with a required `name` and optional `user_id` and `group_id`.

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

api_instance = CbrainClient::TagsApi.new
create_tag_request = CbrainClient::CreateTagRequest.new({tag: CbrainClient::CreateTagRequestTag.new({name: 'name_example'})}) # CreateTagRequest | 

begin
  # Create a tag
  result = api_instance.create_tag(create_tag_request)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling TagsApi->create_tag: #{e}"
end
```

#### Using the create_tag_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Tag>, Integer, Hash)> create_tag_with_http_info(create_tag_request)

```ruby
begin
  # Create a tag
  data, status_code, headers = api_instance.create_tag_with_http_info(create_tag_request)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Tag>
rescue CbrainClient::ApiError => e
  puts "Error when calling TagsApi->create_tag_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **create_tag_request** | [**CreateTagRequest**](CreateTagRequest.md) |  |  |

### Return type

[**Tag**](Tag.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json, application/xml


## delete_tag

> delete_tag(id)

Delete a tag

Deletes a tag owned by the authenticated user.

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

api_instance = CbrainClient::TagsApi.new
id = 789 # Integer | 

begin
  # Delete a tag
  api_instance.delete_tag(id)
rescue CbrainClient::ApiError => e
  puts "Error when calling TagsApi->delete_tag: #{e}"
end
```

#### Using the delete_tag_with_http_info variant

This returns an Array which contains the response data (`nil` in this case), status code and headers.

> <Array(nil, Integer, Hash)> delete_tag_with_http_info(id)

```ruby
begin
  # Delete a tag
  data, status_code, headers = api_instance.delete_tag_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => nil
rescue CbrainClient::ApiError => e
  puts "Error when calling TagsApi->delete_tag_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** |  |  |

### Return type

nil (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: Not defined


## get_tag

> <Tag> get_tag(id)

Get a tag by ID

Looks up a tag among the authenticated user's tags.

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

api_instance = CbrainClient::TagsApi.new
id = 789 # Integer | 

begin
  # Get a tag by ID
  result = api_instance.get_tag(id)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling TagsApi->get_tag: #{e}"
end
```

#### Using the get_tag_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Tag>, Integer, Hash)> get_tag_with_http_info(id)

```ruby
begin
  # Get a tag by ID
  data, status_code, headers = api_instance.get_tag_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Tag>
rescue CbrainClient::ApiError => e
  puts "Error when calling TagsApi->get_tag_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** |  |  |

### Return type

[**Tag**](Tag.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml


## list_tags

> <Array<Tag>> list_tags

List tags

Lists the authenticated user's tags.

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

api_instance = CbrainClient::TagsApi.new

begin
  # List tags
  result = api_instance.list_tags
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling TagsApi->list_tags: #{e}"
end
```

#### Using the list_tags_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Array<Tag>>, Integer, Hash)> list_tags_with_http_info

```ruby
begin
  # List tags
  data, status_code, headers = api_instance.list_tags_with_http_info
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Array<Tag>>
rescue CbrainClient::ApiError => e
  puts "Error when calling TagsApi->list_tags_with_http_info: #{e}"
end
```

### Parameters

This endpoint does not need any parameter.

### Return type

[**Array&lt;Tag&gt;**](Tag.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml


## update_tag_patch

> update_tag_patch(id, update_tag_put_request)

Update a tag

Updates a tag owned by the authenticated user. Send changes inside a `tag` object.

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

api_instance = CbrainClient::TagsApi.new
id = 789 # Integer | 
update_tag_put_request = CbrainClient::UpdateTagPutRequest.new({tag: CbrainClient::UpdateTagPutRequestTag.new}) # UpdateTagPutRequest | 

begin
  # Update a tag
  api_instance.update_tag_patch(id, update_tag_put_request)
rescue CbrainClient::ApiError => e
  puts "Error when calling TagsApi->update_tag_patch: #{e}"
end
```

#### Using the update_tag_patch_with_http_info variant

This returns an Array which contains the response data (`nil` in this case), status code and headers.

> <Array(nil, Integer, Hash)> update_tag_patch_with_http_info(id, update_tag_put_request)

```ruby
begin
  # Update a tag
  data, status_code, headers = api_instance.update_tag_patch_with_http_info(id, update_tag_put_request)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => nil
rescue CbrainClient::ApiError => e
  puts "Error when calling TagsApi->update_tag_patch_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** |  |  |
| **update_tag_put_request** | [**UpdateTagPutRequest**](UpdateTagPutRequest.md) |  |  |

### Return type

nil (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: Not defined


## update_tag_put

> update_tag_put(id, update_tag_put_request)

Update a tag

Updates a tag owned by the authenticated user. Send changes inside a `tag` object.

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

api_instance = CbrainClient::TagsApi.new
id = 789 # Integer | 
update_tag_put_request = CbrainClient::UpdateTagPutRequest.new({tag: CbrainClient::UpdateTagPutRequestTag.new}) # UpdateTagPutRequest | 

begin
  # Update a tag
  api_instance.update_tag_put(id, update_tag_put_request)
rescue CbrainClient::ApiError => e
  puts "Error when calling TagsApi->update_tag_put: #{e}"
end
```

#### Using the update_tag_put_with_http_info variant

This returns an Array which contains the response data (`nil` in this case), status code and headers.

> <Array(nil, Integer, Hash)> update_tag_put_with_http_info(id, update_tag_put_request)

```ruby
begin
  # Update a tag
  data, status_code, headers = api_instance.update_tag_put_with_http_info(id, update_tag_put_request)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => nil
rescue CbrainClient::ApiError => e
  puts "Error when calling TagsApi->update_tag_put_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** |  |  |
| **update_tag_put_request** | [**UpdateTagPutRequest**](UpdateTagPutRequest.md) |  |  |

### Return type

nil (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: Not defined

