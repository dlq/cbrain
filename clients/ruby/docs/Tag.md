# CbrainClient::Tag

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | Unique identifier for the tag | [optional] |
| **name** | **String** | Name of the tag. This holds all the information about what the tag is supposed to indicate about your files. | [optional] |
| **user_id** | **Integer** | The ID of the user that the tag belongs to. | [optional] |
| **group_id** | **Integer** | The ID of the group that the tag belongs to. | [optional] |

## Example

```ruby
require 'cbrain_client'

instance = CbrainClient::Tag.new(
  id: null,
  name: null,
  user_id: null,
  group_id: null
)
```

