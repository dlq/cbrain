# CbrainClient::SessionsApi

All URIs are relative to *http://localhost*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**delete_session**](SessionsApi.md#delete_session) | **DELETE** /session | Destroy the current session |
| [**get_session**](SessionsApi.md#get_session) | **GET** /session | Get session information |
| [**post_session**](SessionsApi.md#post_session) | **POST** /session | Create a new session |


## delete_session

> delete_session

Destroy the current session

Ends the active session and invalidates its API token.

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

api_instance = CbrainClient::SessionsApi.new

begin
  # Destroy the current session
  api_instance.delete_session
rescue CbrainClient::ApiError => e
  puts "Error when calling SessionsApi->delete_session: #{e}"
end
```

#### Using the delete_session_with_http_info variant

This returns an Array which contains the response data (`nil` in this case), status code and headers.

> <Array(nil, Integer, Hash)> delete_session_with_http_info

```ruby
begin
  # Destroy the current session
  data, status_code, headers = api_instance.delete_session_with_http_info
  p status_code # => 2xx
  p headers # => { ... }
  p data # => nil
rescue CbrainClient::ApiError => e
  puts "Error when calling SessionsApi->delete_session_with_http_info: #{e}"
end
```

### Parameters

This endpoint does not need any parameter.

### Return type

nil (empty response body)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: Not defined


## get_session

> <SessionInfo> get_session

Get session information

Returns the active session's API token and user ID.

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

api_instance = CbrainClient::SessionsApi.new

begin
  # Get session information
  result = api_instance.get_session
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling SessionsApi->get_session: #{e}"
end
```

#### Using the get_session_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<SessionInfo>, Integer, Hash)> get_session_with_http_info

```ruby
begin
  # Get session information
  data, status_code, headers = api_instance.get_session_with_http_info
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <SessionInfo>
rescue CbrainClient::ApiError => e
  puts "Error when calling SessionsApi->get_session_with_http_info: #{e}"
end
```

### Parameters

This endpoint does not need any parameter.

### Return type

[**SessionInfo**](SessionInfo.md)

### Authorization

[BrainPortalSessionHeader](../README.md#BrainPortalSessionHeader), [BrainPortalSession](../README.md#BrainPortalSession)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/xml


## post_session

> <SessionInfo> post_session(login, password)

Create a new session

Authenticates a user and returns a session token. Reuses the active session if the caller is already logged in.  ### Use the session token  Save the `cbrain_api_token` returned in the JSON response to `POST /session.json` as `CBRAIN_API_TOKEN`. Send it with each authenticated request. For example, list tags over HTTPS using Rails HTTP token authentication:  ```sh curl -H \"Authorization: Token token=\\\"$CBRAIN_API_TOKEN\\\"\" \\   'https://portal.example.org/tags.json' ```  Clients configured for the OpenAPI query parameter can send the same token as `cbrain_api_token`:  ```sh curl --get --data-urlencode \"cbrain_api_token=$CBRAIN_API_TOKEN\" \\   'https://portal.example.org/tags.json' ```  Treat the token like a password. Prefer the header in manual requests to keep the token out of URLs.

### Examples

```ruby
require 'time'
require 'cbrain_client'

api_instance = CbrainClient::SessionsApi.new
login = 'login_example' # String | The username of the user trying to connect.
password = 'password_example' # String | The password of the user

begin
  # Create a new session
  result = api_instance.post_session(login, password)
  p result
rescue CbrainClient::ApiError => e
  puts "Error when calling SessionsApi->post_session: #{e}"
end
```

#### Using the post_session_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<SessionInfo>, Integer, Hash)> post_session_with_http_info(login, password)

```ruby
begin
  # Create a new session
  data, status_code, headers = api_instance.post_session_with_http_info(login, password)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <SessionInfo>
rescue CbrainClient::ApiError => e
  puts "Error when calling SessionsApi->post_session_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **login** | **String** | The username of the user trying to connect. |  |
| **password** | **String** | The password of the user |  |

### Return type

[**SessionInfo**](SessionInfo.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: application/x-www-form-urlencoded
- **Accept**: application/json, application/xml

