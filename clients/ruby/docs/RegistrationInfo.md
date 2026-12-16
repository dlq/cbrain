# CbrainClient::RegistrationInfo

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **notice** | **String** |  | [optional] |
| **error** | **String** |  | [optional] |
| **newly_registered_userfiles** | [**Array&lt;Userfile&gt;**](Userfile.md) |  | [optional] |
| **previously_registered_userfiles** | [**Array&lt;Userfile&gt;**](Userfile.md) |  | [optional] |
| **userfiles_in_transit** | [**Array&lt;Userfile&gt;**](Userfile.md) |  | [optional] |
| **num_unregistered** | **Integer** |  | [optional] |
| **num_erased** | **Integer** |  | [optional] |

## Example

```ruby
require 'cbrain_client'

instance = CbrainClient::RegistrationInfo.new(
  notice: null,
  error: null,
  newly_registered_userfiles: null,
  previously_registered_userfiles: null,
  userfiles_in_transit: null,
  num_unregistered: null,
  num_erased: null
)
```

