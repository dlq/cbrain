# CbrainClient::ToolConfigsApi

All URIs are relative to *http://localhost*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**get_tool_configs**](ToolConfigsApi.md#get_tool_configs) | **GET** /tool_configs | Get a list of tool versions installed. |
| [**get_tool_configs_id**](ToolConfigsApi.md#get_tool_configs_id) | **GET** /tool_configs/{id} | Get information about a particular tool configuration |


## get_tool_configs

> <Array<ToolConfig>> get_tool_configs(opts)

Get a list of tool versions installed.

Lists installed tool configurations.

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

api_instance = CbrainClient::ToolConfigsApi.new
opts = {
  page: 56, # Integer | Page number when paginating. See also the per_page parameter
  per_page: 56 # Integer | Size of each page when paginating. See also the page parameter
}

begin
  # Get a list of tool versions installed.
  result = api_instance.get_tool_configs(opts)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling ToolConfigsApi->get_tool_configs: #{e}"
end
```

#### Using the get_tool_configs_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Array<ToolConfig>>, Integer, Hash)> get_tool_configs_with_http_info(opts)

```ruby
begin
  # Get a list of tool versions installed.
  data, status_code, headers = api_instance.get_tool_configs_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Array<ToolConfig>>
rescue CbrainClient::ApiError => e
  puts "Error when calling ToolConfigsApi->get_tool_configs_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **page** | **Integer** | Page number when paginating. See also the per_page parameter | [optional] |
| **per_page** | **Integer** | Size of each page when paginating. See also the page parameter | [optional] |

### Return type

[**Array&lt;ToolConfig&gt;**](ToolConfig.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml


## get_tool_configs_id

> <ToolConfig> get_tool_configs_id(id)

Get information about a particular tool configuration

Returns the configuration for a tool on a specific execution server.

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

api_instance = CbrainClient::ToolConfigsApi.new
id = 56 # Integer | the ID of the configuration

begin
  # Get information about a particular tool configuration
  result = api_instance.get_tool_configs_id(id)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling ToolConfigsApi->get_tool_configs_id: #{e}"
end
```

#### Using the get_tool_configs_id_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<ToolConfig>, Integer, Hash)> get_tool_configs_id_with_http_info(id)

```ruby
begin
  # Get information about a particular tool configuration
  data, status_code, headers = api_instance.get_tool_configs_id_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <ToolConfig>
rescue CbrainClient::ApiError => e
  puts "Error when calling ToolConfigsApi->get_tool_configs_id_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | the ID of the configuration |  |

### Return type

[**ToolConfig**](ToolConfig.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml

