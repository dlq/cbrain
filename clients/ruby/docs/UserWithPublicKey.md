# CbrainClient::UserWithPublicKey

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | Unique numerical ID for the user. | [optional] |
| **login** | **String** | UNIX-style username. | [optional] |
| **full_name** | **String** | Full name of the user. | [optional] |
| **email** | **String** | email address of the user. | [optional] |
| **type** | **String** | Classification of user permission level | [optional] |
| **site_id** | **Integer** | ID of the site affiliation for the user. | [optional] |
| **time_zone** | **String** | time-zone (should make it this an enum) | [optional] |
| **city** | **String** | city where the user is located | [optional] |
| **last_connected_at** | **Time** | time of last connection by the user. (can be empty) | [optional] |
| **account_locked** | **Boolean** | Whether or not the account is locked. | [optional] |
| **public_key** | **String** | The user&#39;s SSH public key. | [optional] |

## Example

```ruby
require 'cbrain_client'

instance = CbrainClient::UserWithPublicKey.new(
  id: null,
  login: null,
  full_name: null,
  email: null,
  type: null,
  site_id: null,
  time_zone: null,
  city: null,
  last_connected_at: null,
  account_locked: null,
  public_key: null
)
```

