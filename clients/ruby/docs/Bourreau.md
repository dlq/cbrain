# CbrainClient::Bourreau

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | Unique numerical ID for the bourreau. | [optional] |
| **name** | **String** | Name given by the creator to the bourreau. | [optional] |
| **user_id** | **Integer** | ID of the creator of the bourreau. | [optional] |
| **group_id** | **Integer** | ID of the group allowed to use the bourreau. | [optional] |
| **online** | **Boolean** | online | [optional] |
| **read_only** | **Boolean** | Specifies whether the bourreau is read-only or can be modified. | [optional] |
| **description** | **String** | Description of the bourreau. | [optional] |

## Example

```ruby
require 'cbrain_client'

instance = CbrainClient::Bourreau.new(
  id: null,
  name: null,
  user_id: null,
  group_id: null,
  online: null,
  read_only: null,
  description: null
)
```

