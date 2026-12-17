# CbrainClient::UserModReqUser

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **login** | **String** |  | [optional] |
| **password** | **String** |  | [optional] |
| **password_confirmation** | **String** |  | [optional] |
| **full_name** | **String** |  | [optional] |
| **email** | **String** |  | [optional] |
| **city** | **String** |  | [optional] |
| **country** | **String** |  | [optional] |
| **time_zone** | **String** |  | [optional] |
| **type** | **String** |  | [optional][default to &#39;NormalUser&#39;] |
| **site_id** | **Integer** |  | [optional] |
| **account_locked** | **Boolean** |  | [optional] |
| **group_ids** | **Array&lt;Integer&gt;** |  | [optional] |
| **access_profile_ids** | **Array&lt;Integer&gt;** |  | [optional] |

## Example

```ruby
require 'cbrain_client'

instance = CbrainClient::UserModReqUser.new(
  login: null,
  password: null,
  password_confirmation: null,
  full_name: null,
  email: null,
  city: null,
  country: null,
  time_zone: null,
  type: null,
  site_id: null,
  account_locked: null,
  group_ids: null,
  access_profile_ids: null
)
```

