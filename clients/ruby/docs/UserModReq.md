# CbrainClient::UserModReq

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **user** | [**UserModReqUser**](UserModReqUser.md) |  | [optional] |
| **no_password_reset_needed** | **Integer** | Set to 1 to skip the first-login password reset. | [optional][default to 0] |
| **force_password_reset** | **Boolean** | Require a password change on next login. | [optional] |

## Example

```ruby
require 'cbrain_client'

instance = CbrainClient::UserModReq.new(
  user: null,
  no_password_reset_needed: null,
  force_password_reset: null
)
```

