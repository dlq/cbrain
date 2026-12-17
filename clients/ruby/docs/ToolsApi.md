# CbrainClient::ToolsApi

All URIs are relative to *http://localhost*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**get_tools**](ToolsApi.md#get_tools) | **GET** /tools | Get the list of Tools. |


## get_tools

> <Array<Tool>> get_tools(opts)

Get the list of Tools.

Lists CBRAIN tools, which run scientific programs on input Userfiles.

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

api_instance = CbrainClient::ToolsApi.new
opts = {
  page: 56, # Integer | Page number when paginating. See also the per_page parameter
  per_page: 56 # Integer | Size of each page when paginating. See also the page parameter
}

begin
  # Get the list of Tools.
  result = api_instance.get_tools(opts)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling ToolsApi->get_tools: #{e}"
end
```

#### Using the get_tools_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Array<Tool>>, Integer, Hash)> get_tools_with_http_info(opts)

```ruby
begin
  # Get the list of Tools.
  data, status_code, headers = api_instance.get_tools_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Array<Tool>>
rescue CbrainClient::ApiError => e
  puts "Error when calling ToolsApi->get_tools_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **page** | **Integer** | Page number when paginating. See also the per_page parameter | [optional] |
| **per_page** | **Integer** | Size of each page when paginating. See also the page parameter | [optional] |

### Return type

[**Array&lt;Tool&gt;**](Tool.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml

