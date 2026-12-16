# CbrainClient::DataProvidersApi

All URIs are relative to *http://localhost*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**get_data_providers**](DataProvidersApi.md#get_data_providers) | **GET** /data_providers | Get a list of the Data Providers available to the current user. |
| [**get_data_providers_id**](DataProvidersApi.md#get_data_providers_id) | **GET** /data_providers/{id} | Get information on a particular Data Provider. |
| [**get_data_providers_id_browse**](DataProvidersApi.md#get_data_providers_id_browse) | **GET** /data_providers/{id}/browse | List the files on a Data Provider. |
| [**get_data_providers_id_is_alive**](DataProvidersApi.md#get_data_providers_id_is_alive) | **GET** /data_providers/{id}/is_alive | Pings a Data Provider to check if it is running. |
| [**post_data_providers_id_delete**](DataProvidersApi.md#post_data_providers_id_delete) | **POST** /data_providers/{id}/delete | Deletes unregistered files from a CBRAIN Data provider. |
| [**post_data_providers_id_register**](DataProvidersApi.md#post_data_providers_id_register) | **POST** /data_providers/{id}/register | Registers a file as a Userfile in CBRAIN. |
| [**post_data_providers_id_unregister**](DataProvidersApi.md#post_data_providers_id_unregister) | **POST** /data_providers/{id}/unregister | Unregisters files as Userfile in CBRAIN. |


## get_data_providers

> <Array<DataProvider>> get_data_providers(opts)

Get a list of the Data Providers available to the current user.

Lists data providers accessible to the authenticated user.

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

api_instance = CbrainClient::DataProvidersApi.new
opts = {
  page: 56, # Integer | Page number when paginating. See also the per_page parameter
  per_page: 56 # Integer | Size of each page when paginating. See also the page parameter
}

begin
  # Get a list of the Data Providers available to the current user.
  result = api_instance.get_data_providers(opts)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling DataProvidersApi->get_data_providers: #{e}"
end
```

#### Using the get_data_providers_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Array<DataProvider>>, Integer, Hash)> get_data_providers_with_http_info(opts)

```ruby
begin
  # Get a list of the Data Providers available to the current user.
  data, status_code, headers = api_instance.get_data_providers_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Array<DataProvider>>
rescue CbrainClient::ApiError => e
  puts "Error when calling DataProvidersApi->get_data_providers_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **page** | **Integer** | Page number when paginating. See also the per_page parameter | [optional] |
| **per_page** | **Integer** | Size of each page when paginating. See also the page parameter | [optional] |

### Return type

[**Array&lt;DataProvider&gt;**](DataProvider.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml


## get_data_providers_id

> <DataProvider> get_data_providers_id(id)

Get information on a particular Data Provider.

Returns the data provider with the given ID.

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

api_instance = CbrainClient::DataProvidersApi.new
id = 56 # Integer | ID of the Data Provider to get information on.

begin
  # Get information on a particular Data Provider.
  result = api_instance.get_data_providers_id(id)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling DataProvidersApi->get_data_providers_id: #{e}"
end
```

#### Using the get_data_providers_id_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<DataProvider>, Integer, Hash)> get_data_providers_id_with_http_info(id)

```ruby
begin
  # Get information on a particular Data Provider.
  data, status_code, headers = api_instance.get_data_providers_id_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <DataProvider>
rescue CbrainClient::ApiError => e
  puts "Error when calling DataProvidersApi->get_data_providers_id_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | ID of the Data Provider to get information on. |  |

### Return type

[**DataProvider**](DataProvider.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml


## get_data_providers_id_browse

> <Array<FileInfo>> get_data_providers_id_browse(id)

List the files on a Data Provider.

Lists files on the data provider, including unregistered files and accessible Userfiles.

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

api_instance = CbrainClient::DataProvidersApi.new
id = 56 # Integer | The ID of the Data Provider to browse.

begin
  # List the files on a Data Provider.
  result = api_instance.get_data_providers_id_browse(id)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling DataProvidersApi->get_data_providers_id_browse: #{e}"
end
```

#### Using the get_data_providers_id_browse_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Array<FileInfo>>, Integer, Hash)> get_data_providers_id_browse_with_http_info(id)

```ruby
begin
  # List the files on a Data Provider.
  data, status_code, headers = api_instance.get_data_providers_id_browse_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Array<FileInfo>>
rescue CbrainClient::ApiError => e
  puts "Error when calling DataProvidersApi->get_data_providers_id_browse_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | The ID of the Data Provider to browse. |  |

### Return type

[**Array&lt;FileInfo&gt;**](FileInfo.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml


## get_data_providers_id_is_alive

> String get_data_providers_id_is_alive(id)

Pings a Data Provider to check if it is running.

Checks whether the data provider is reachable.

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

api_instance = CbrainClient::DataProvidersApi.new
id = 789 # Integer | The ID of the Data Provider to query.

begin
  # Pings a Data Provider to check if it is running.
  result = api_instance.get_data_providers_id_is_alive(id)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling DataProvidersApi->get_data_providers_id_is_alive: #{e}"
end
```

#### Using the get_data_providers_id_is_alive_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(String, Integer, Hash)> get_data_providers_id_is_alive_with_http_info(id)

```ruby
begin
  # Pings a Data Provider to check if it is running.
  data, status_code, headers = api_instance.get_data_providers_id_is_alive_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => String
rescue CbrainClient::ApiError => e
  puts "Error when calling DataProvidersApi->get_data_providers_id_is_alive_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | The ID of the Data Provider to query. |  |

### Return type

**String**

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml


## post_data_providers_id_delete

> <RegistrationInfo> post_data_providers_id_delete(id, multi_registration_mod_req)

Deletes unregistered files from a CBRAIN Data provider.

Deletes unregistered files from the data provider.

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

api_instance = CbrainClient::DataProvidersApi.new
id = 56 # Integer | The ID of the Data Provider to delete files from.
multi_registration_mod_req = CbrainClient::MultiRegistrationModReq.new # MultiRegistrationModReq | Arrays containing the files to delete.

begin
  # Deletes unregistered files from a CBRAIN Data provider.
  result = api_instance.post_data_providers_id_delete(id, multi_registration_mod_req)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling DataProvidersApi->post_data_providers_id_delete: #{e}"
end
```

#### Using the post_data_providers_id_delete_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<RegistrationInfo>, Integer, Hash)> post_data_providers_id_delete_with_http_info(id, multi_registration_mod_req)

```ruby
begin
  # Deletes unregistered files from a CBRAIN Data provider.
  data, status_code, headers = api_instance.post_data_providers_id_delete_with_http_info(id, multi_registration_mod_req)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <RegistrationInfo>
rescue CbrainClient::ApiError => e
  puts "Error when calling DataProvidersApi->post_data_providers_id_delete_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | The ID of the Data Provider to delete files from. |  |
| **multi_registration_mod_req** | [**MultiRegistrationModReq**](MultiRegistrationModReq.md) | Arrays containing the files to delete. |  |

### Return type

[**RegistrationInfo**](RegistrationInfo.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json, application/xml


## post_data_providers_id_register

> <RegistrationInfo> post_data_providers_id_register(id, multi_registration_mod_req)

Registers a file as a Userfile in CBRAIN.

Registers files already uploaded to the data provider as Userfiles. Specify each file's type and optionally copy or move the registered files to another provider.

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

api_instance = CbrainClient::DataProvidersApi.new
id = 56 # Integer | The ID of the Data Provider to register files on.
multi_registration_mod_req = CbrainClient::MultiRegistrationModReq.new # MultiRegistrationModReq | Arrays containing the filenames and types to register.

begin
  # Registers a file as a Userfile in CBRAIN.
  result = api_instance.post_data_providers_id_register(id, multi_registration_mod_req)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling DataProvidersApi->post_data_providers_id_register: #{e}"
end
```

#### Using the post_data_providers_id_register_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<RegistrationInfo>, Integer, Hash)> post_data_providers_id_register_with_http_info(id, multi_registration_mod_req)

```ruby
begin
  # Registers a file as a Userfile in CBRAIN.
  data, status_code, headers = api_instance.post_data_providers_id_register_with_http_info(id, multi_registration_mod_req)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <RegistrationInfo>
rescue CbrainClient::ApiError => e
  puts "Error when calling DataProvidersApi->post_data_providers_id_register_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | The ID of the Data Provider to register files on. |  |
| **multi_registration_mod_req** | [**MultiRegistrationModReq**](MultiRegistrationModReq.md) | Arrays containing the filenames and types to register. |  |

### Return type

[**RegistrationInfo**](RegistrationInfo.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json, application/xml


## post_data_providers_id_unregister

> <RegistrationInfo> post_data_providers_id_unregister(id, multi_registration_mod_req)

Unregisters files as Userfile in CBRAIN.

Removes Userfile records from CBRAIN and leaves their files on the data provider.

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

api_instance = CbrainClient::DataProvidersApi.new
id = 56 # Integer | The ID of the Data Provider to unregister files from.
multi_registration_mod_req = CbrainClient::MultiRegistrationModReq.new # MultiRegistrationModReq | Arrays containing the filenames to unregister.

begin
  # Unregisters files as Userfile in CBRAIN.
  result = api_instance.post_data_providers_id_unregister(id, multi_registration_mod_req)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling DataProvidersApi->post_data_providers_id_unregister: #{e}"
end
```

#### Using the post_data_providers_id_unregister_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<RegistrationInfo>, Integer, Hash)> post_data_providers_id_unregister_with_http_info(id, multi_registration_mod_req)

```ruby
begin
  # Unregisters files as Userfile in CBRAIN.
  data, status_code, headers = api_instance.post_data_providers_id_unregister_with_http_info(id, multi_registration_mod_req)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <RegistrationInfo>
rescue CbrainClient::ApiError => e
  puts "Error when calling DataProvidersApi->post_data_providers_id_unregister_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | The ID of the Data Provider to unregister files from. |  |
| **multi_registration_mod_req** | [**MultiRegistrationModReq**](MultiRegistrationModReq.md) | Arrays containing the filenames to unregister. |  |

### Return type

[**RegistrationInfo**](RegistrationInfo.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json, application/xml

