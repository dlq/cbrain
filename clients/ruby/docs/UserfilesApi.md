# CbrainClient::UserfilesApi

All URIs are relative to *http://localhost*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**delete_userfiles_delete_files**](UserfilesApi.md#delete_userfiles_delete_files) | **DELETE** /userfiles/delete_files | Delete several files that have been registered as Userfiles |
| [**get_userfiles**](UserfilesApi.md#get_userfiles) | **GET** /userfiles | List of the Userfiles accessible to the current user. |
| [**get_userfiles_id**](UserfilesApi.md#get_userfiles_id) | **GET** /userfiles/{id} | Get information on a Userfile. |
| [**get_userfiles_id_content**](UserfilesApi.md#get_userfiles_id_content) | **GET** /userfiles/{id}/content | Get the content of a Userfile |
| [**post_userfiles**](UserfilesApi.md#post_userfiles) | **POST** /userfiles | Creates a new Userfile and upload its content. |
| [**post_userfiles_change_provider**](UserfilesApi.md#post_userfiles_change_provider) | **POST** /userfiles/change_provider | Moves the Userfiles from their current Data Provider to a new one. |
| [**post_userfiles_compress**](UserfilesApi.md#post_userfiles_compress) | **POST** /userfiles/compress | Compresses many Userfiles each into their own GZIP archive. |
| [**post_userfiles_download**](UserfilesApi.md#post_userfiles_download) | **POST** /userfiles/download | Download several files |
| [**post_userfiles_sync_multiple**](UserfilesApi.md#post_userfiles_sync_multiple) | **POST** /userfiles/sync_multiple | Syncs Userfiles to the local Data Providers cache. |
| [**post_userfiles_uncompress**](UserfilesApi.md#post_userfiles_uncompress) | **POST** /userfiles/uncompress | Uncompresses many Userfiles. |
| [**put_userfiles_id**](UserfilesApi.md#put_userfiles_id) | **PUT** /userfiles/{id} | Update information on a Userfile. |


## delete_userfiles_delete_files

> delete_userfiles_delete_files(multi_userfiles_mod_req)

Delete several files that have been registered as Userfiles

Queues deletion of the selected Userfiles.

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

api_instance = CbrainClient::UserfilesApi.new
multi_userfiles_mod_req = CbrainClient::MultiUserfilesModReq.new # MultiUserfilesModReq | The IDs of the files to destroy.

begin
  # Delete several files that have been registered as Userfiles
  api_instance.delete_userfiles_delete_files(multi_userfiles_mod_req)
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->delete_userfiles_delete_files: #{e}"
end
```

#### Using the delete_userfiles_delete_files_with_http_info variant

This returns an Array which contains the response data (`nil` in this case), status code and headers.

> <Array(nil, Integer, Hash)> delete_userfiles_delete_files_with_http_info(multi_userfiles_mod_req)

```ruby
begin
  # Delete several files that have been registered as Userfiles
  data, status_code, headers = api_instance.delete_userfiles_delete_files_with_http_info(multi_userfiles_mod_req)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => nil
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->delete_userfiles_delete_files_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **multi_userfiles_mod_req** | [**MultiUserfilesModReq**](MultiUserfilesModReq.md) | The IDs of the files to destroy. |  |

### Return type

nil (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: Not defined


## get_userfiles

> <Array<Userfile>> get_userfiles(opts)

List of the Userfiles accessible to the current user.

Lists Userfiles accessible to the authenticated user.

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

api_instance = CbrainClient::UserfilesApi.new
opts = {
  page: 56, # Integer | Page number when paginating. See also the per_page parameter
  per_page: 56 # Integer | Size of each page when paginating. See also the page parameter
}

begin
  # List of the Userfiles accessible to the current user.
  result = api_instance.get_userfiles(opts)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->get_userfiles: #{e}"
end
```

#### Using the get_userfiles_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Array<Userfile>>, Integer, Hash)> get_userfiles_with_http_info(opts)

```ruby
begin
  # List of the Userfiles accessible to the current user.
  data, status_code, headers = api_instance.get_userfiles_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Array<Userfile>>
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->get_userfiles_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **page** | **Integer** | Page number when paginating. See also the per_page parameter | [optional] |
| **per_page** | **Integer** | Size of each page when paginating. See also the page parameter | [optional] |

### Return type

[**Array&lt;Userfile&gt;**](Userfile.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml


## get_userfiles_id

> <Userfile> get_userfiles_id(id)

Get information on a Userfile.

Returns a Userfile's owner, project, description, storage location, and sync status.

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

api_instance = CbrainClient::UserfilesApi.new
id = 56 # Integer | The ID number of the Userfile to get information on.

begin
  # Get information on a Userfile.
  result = api_instance.get_userfiles_id(id)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->get_userfiles_id: #{e}"
end
```

#### Using the get_userfiles_id_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Userfile>, Integer, Hash)> get_userfiles_id_with_http_info(id)

```ruby
begin
  # Get information on a Userfile.
  data, status_code, headers = api_instance.get_userfiles_id_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Userfile>
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->get_userfiles_id_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | The ID number of the Userfile to get information on. |  |

### Return type

[**Userfile**](Userfile.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml


## get_userfiles_id_content

> File get_userfiles_id_content(id)

Get the content of a Userfile

Downloads the contents of a Userfile.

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

api_instance = CbrainClient::UserfilesApi.new
id = 56 # Integer | The ID number of the Userfile to download

begin
  # Get the content of a Userfile
  result = api_instance.get_userfiles_id_content(id)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->get_userfiles_id_content: #{e}"
end
```

#### Using the get_userfiles_id_content_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(File, Integer, Hash)> get_userfiles_id_content_with_http_info(id)

```ruby
begin
  # Get the content of a Userfile
  data, status_code, headers = api_instance.get_userfiles_id_content_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => File
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->get_userfiles_id_content_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | The ID number of the Userfile to download |  |

### Return type

**File**

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/*, text/*


## post_userfiles

> Object post_userfiles(upload_file, data_provider_id, userfile_group_id, file_type, opts)

Creates a new Userfile and upload its content.

Registers an uploaded file as a Userfile owned by the authenticated user.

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

api_instance = CbrainClient::UserfilesApi.new
upload_file = File.new('/path/to/some/file') # File | File content to upload to CBRAIN
data_provider_id = 56 # Integer | The ID of the Data Provider to upload the file to.
userfile_group_id = 56 # Integer | ID of the group that will have access to the Userfile
file_type = 'file_type_example' # String | The type of the file
opts = {
  _do_extract: '_do_extract_example', # String | set to the string 'on' to indicate that the uploaded content is a tar.gz or .zip archive that need to be extracted. See also the parameter _up_ex_mode
  _up_ex_mode: '_up_ex_mode_example' # String | if '_do_extract' is set to 'on', set this to 'collection' to create a single collection, or 'multiple' to create one file per entry in the uploaded content
}

begin
  # Creates a new Userfile and upload its content.
  result = api_instance.post_userfiles(upload_file, data_provider_id, userfile_group_id, file_type, opts)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->post_userfiles: #{e}"
end
```

#### Using the post_userfiles_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(Object, Integer, Hash)> post_userfiles_with_http_info(upload_file, data_provider_id, userfile_group_id, file_type, opts)

```ruby
begin
  # Creates a new Userfile and upload its content.
  data, status_code, headers = api_instance.post_userfiles_with_http_info(upload_file, data_provider_id, userfile_group_id, file_type, opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => Object
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->post_userfiles_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **upload_file** | **File** | File content to upload to CBRAIN |  |
| **data_provider_id** | **Integer** | The ID of the Data Provider to upload the file to. |  |
| **userfile_group_id** | **Integer** | ID of the group that will have access to the Userfile |  |
| **file_type** | **String** | The type of the file | [default to &#39;SingleFile&#39;] |
| **_do_extract** | **String** | set to the string &#39;on&#39; to indicate that the uploaded content is a tar.gz or .zip archive that need to be extracted. See also the parameter _up_ex_mode | [optional] |
| **_up_ex_mode** | **String** | if &#39;_do_extract&#39; is set to &#39;on&#39;, set this to &#39;collection&#39; to create a single collection, or &#39;multiple&#39; to create one file per entry in the uploaded content | [optional] |

### Return type

**Object**

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: multipart/form-data
- **Accept**: application/json, application/xml


## post_userfiles_change_provider

> post_userfiles_change_provider(multi_userfiles_mod_req)

Moves the Userfiles from their current Data Provider to a new one.

Queues a copy or move of the selected Userfiles to another data provider.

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

api_instance = CbrainClient::UserfilesApi.new
multi_userfiles_mod_req = CbrainClient::MultiUserfilesModReq.new # MultiUserfilesModReq | The IDs of the files to move.

begin
  # Moves the Userfiles from their current Data Provider to a new one.
  api_instance.post_userfiles_change_provider(multi_userfiles_mod_req)
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->post_userfiles_change_provider: #{e}"
end
```

#### Using the post_userfiles_change_provider_with_http_info variant

This returns an Array which contains the response data (`nil` in this case), status code and headers.

> <Array(nil, Integer, Hash)> post_userfiles_change_provider_with_http_info(multi_userfiles_mod_req)

```ruby
begin
  # Moves the Userfiles from their current Data Provider to a new one.
  data, status_code, headers = api_instance.post_userfiles_change_provider_with_http_info(multi_userfiles_mod_req)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => nil
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->post_userfiles_change_provider_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **multi_userfiles_mod_req** | [**MultiUserfilesModReq**](MultiUserfilesModReq.md) | The IDs of the files to move. |  |

### Return type

nil (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: Not defined


## post_userfiles_compress

> post_userfiles_compress(multi_userfiles_mod_req)

Compresses many Userfiles each into their own GZIP archive.

Compresses each selected Userfile into its own gzip archive.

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

api_instance = CbrainClient::UserfilesApi.new
multi_userfiles_mod_req = CbrainClient::MultiUserfilesModReq.new # MultiUserfilesModReq | The IDs of the files to compress.

begin
  # Compresses many Userfiles each into their own GZIP archive.
  api_instance.post_userfiles_compress(multi_userfiles_mod_req)
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->post_userfiles_compress: #{e}"
end
```

#### Using the post_userfiles_compress_with_http_info variant

This returns an Array which contains the response data (`nil` in this case), status code and headers.

> <Array(nil, Integer, Hash)> post_userfiles_compress_with_http_info(multi_userfiles_mod_req)

```ruby
begin
  # Compresses many Userfiles each into their own GZIP archive.
  data, status_code, headers = api_instance.post_userfiles_compress_with_http_info(multi_userfiles_mod_req)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => nil
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->post_userfiles_compress_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **multi_userfiles_mod_req** | [**MultiUserfilesModReq**](MultiUserfilesModReq.md) | The IDs of the files to compress. |  |

### Return type

nil (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: Not defined


## post_userfiles_download

> File post_userfiles_download(multi_userfiles_mod_req)

Download several files

Downloads one Userfile directly or bundles several into a tar.gz archive.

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

api_instance = CbrainClient::UserfilesApi.new
multi_userfiles_mod_req = CbrainClient::MultiUserfilesModReq.new # MultiUserfilesModReq | The IDs of the files to be downloaded. If more than one file is specified, they will be zipped into a gzip archive.

begin
  # Download several files
  result = api_instance.post_userfiles_download(multi_userfiles_mod_req)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->post_userfiles_download: #{e}"
end
```

#### Using the post_userfiles_download_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(File, Integer, Hash)> post_userfiles_download_with_http_info(multi_userfiles_mod_req)

```ruby
begin
  # Download several files
  data, status_code, headers = api_instance.post_userfiles_download_with_http_info(multi_userfiles_mod_req)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => File
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->post_userfiles_download_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **multi_userfiles_mod_req** | [**MultiUserfilesModReq**](MultiUserfilesModReq.md) | The IDs of the files to be downloaded. If more than one file is specified, they will be zipped into a gzip archive. |  |

### Return type

**File**

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: application/*, text/*


## post_userfiles_sync_multiple

> post_userfiles_sync_multiple(multi_userfiles_mod_req)

Syncs Userfiles to the local Data Providers cache.

Synchronizes selected Userfiles with the local cache. Run this explicitly when a file changes outside CBRAIN.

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

api_instance = CbrainClient::UserfilesApi.new
multi_userfiles_mod_req = CbrainClient::MultiUserfilesModReq.new # MultiUserfilesModReq | The IDs of the files to synchronize.

begin
  # Syncs Userfiles to the local Data Providers cache.
  api_instance.post_userfiles_sync_multiple(multi_userfiles_mod_req)
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->post_userfiles_sync_multiple: #{e}"
end
```

#### Using the post_userfiles_sync_multiple_with_http_info variant

This returns an Array which contains the response data (`nil` in this case), status code and headers.

> <Array(nil, Integer, Hash)> post_userfiles_sync_multiple_with_http_info(multi_userfiles_mod_req)

```ruby
begin
  # Syncs Userfiles to the local Data Providers cache.
  data, status_code, headers = api_instance.post_userfiles_sync_multiple_with_http_info(multi_userfiles_mod_req)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => nil
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->post_userfiles_sync_multiple_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **multi_userfiles_mod_req** | [**MultiUserfilesModReq**](MultiUserfilesModReq.md) | The IDs of the files to synchronize. |  |

### Return type

nil (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: Not defined


## post_userfiles_uncompress

> post_userfiles_uncompress(multi_userfiles_mod_req)

Uncompresses many Userfiles.

Extracts the selected Userfile archives.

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

api_instance = CbrainClient::UserfilesApi.new
multi_userfiles_mod_req = CbrainClient::MultiUserfilesModReq.new # MultiUserfilesModReq | The IDs of the files to uncompress.

begin
  # Uncompresses many Userfiles.
  api_instance.post_userfiles_uncompress(multi_userfiles_mod_req)
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->post_userfiles_uncompress: #{e}"
end
```

#### Using the post_userfiles_uncompress_with_http_info variant

This returns an Array which contains the response data (`nil` in this case), status code and headers.

> <Array(nil, Integer, Hash)> post_userfiles_uncompress_with_http_info(multi_userfiles_mod_req)

```ruby
begin
  # Uncompresses many Userfiles.
  data, status_code, headers = api_instance.post_userfiles_uncompress_with_http_info(multi_userfiles_mod_req)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => nil
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->post_userfiles_uncompress_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **multi_userfiles_mod_req** | [**MultiUserfilesModReq**](MultiUserfilesModReq.md) | The IDs of the files to uncompress. |  |

### Return type

nil (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: Not defined


## put_userfiles_id

> put_userfiles_id(id, userfile_mod_req)

Update information on a Userfile.

Updates a Userfile's metadata.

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

api_instance = CbrainClient::UserfilesApi.new
id = 789 # Integer | The ID number of the Userfile to update.
userfile_mod_req = CbrainClient::UserfileModReq.new # UserfileModReq | 

begin
  # Update information on a Userfile.
  api_instance.put_userfiles_id(id, userfile_mod_req)
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->put_userfiles_id: #{e}"
end
```

#### Using the put_userfiles_id_with_http_info variant

This returns an Array which contains the response data (`nil` in this case), status code and headers.

> <Array(nil, Integer, Hash)> put_userfiles_id_with_http_info(id, userfile_mod_req)

```ruby
begin
  # Update information on a Userfile.
  data, status_code, headers = api_instance.put_userfiles_id_with_http_info(id, userfile_mod_req)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => nil
rescue CbrainClient::ApiError => e
  puts "Error when calling UserfilesApi->put_userfiles_id_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | The ID number of the Userfile to update. |  |
| **userfile_mod_req** | [**UserfileModReq**](UserfileModReq.md) |  |  |

### Return type

nil (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: Not defined

