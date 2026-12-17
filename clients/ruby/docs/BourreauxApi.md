# CbrainClient::BourreauxApi

All URIs are relative to *http://localhost*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**get_bourreaux**](BourreauxApi.md#get_bourreaux) | **GET** /bourreaux | Get a list of the Bourreaux available to be used by the current user. |
| [**get_bourreaux_id**](BourreauxApi.md#get_bourreaux_id) | **GET** /bourreaux/{id} | Get information about a Bourreau. |


## get_bourreaux

> <Array<Bourreau>> get_bourreaux(opts)

Get a list of the Bourreaux available to be used by the current user.

Lists execution servers (Bourreaux).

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

api_instance = CbrainClient::BourreauxApi.new
opts = {
  page: 56, # Integer | Page number when paginating. See also the per_page parameter
  per_page: 56 # Integer | Size of each page when paginating. See also the page parameter
}

begin
  # Get a list of the Bourreaux available to be used by the current user.
  result = api_instance.get_bourreaux(opts)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling BourreauxApi->get_bourreaux: #{e}"
end
```

#### Using the get_bourreaux_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Array<Bourreau>>, Integer, Hash)> get_bourreaux_with_http_info(opts)

```ruby
begin
  # Get a list of the Bourreaux available to be used by the current user.
  data, status_code, headers = api_instance.get_bourreaux_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Array<Bourreau>>
rescue CbrainClient::ApiError => e
  puts "Error when calling BourreauxApi->get_bourreaux_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **page** | **Integer** | Page number when paginating. See also the per_page parameter | [optional] |
| **per_page** | **Integer** | Size of each page when paginating. See also the page parameter | [optional] |

### Return type

[**Array&lt;Bourreau&gt;**](Bourreau.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml


## get_bourreaux_id

> <Bourreau> get_bourreaux_id(id)

Get information about a Bourreau.

Returns the execution server with the given ID.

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

api_instance = CbrainClient::BourreauxApi.new
id = 56 # Integer | ID of the Bourreau to get information on.

begin
  # Get information about a Bourreau.
  result = api_instance.get_bourreaux_id(id)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling BourreauxApi->get_bourreaux_id: #{e}"
end
```

#### Using the get_bourreaux_id_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Bourreau>, Integer, Hash)> get_bourreaux_id_with_http_info(id)

```ruby
begin
  # Get information about a Bourreau.
  data, status_code, headers = api_instance.get_bourreaux_id_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Bourreau>
rescue CbrainClient::ApiError => e
  puts "Error when calling BourreauxApi->get_bourreaux_id_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | ID of the Bourreau to get information on. |  |

### Return type

[**Bourreau**](Bourreau.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml

