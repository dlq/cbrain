# CbrainClient::Group

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | ID number of the group. | [optional] |
| **name** | **String** | Name of the group. | [optional] |
| **description** | **String** | Description of the group. | [optional] |
| **type** | **String** | Type of group. | [optional] |
| **site_id** | **Integer** | ID of the site associated with the group. | [optional] |
| **invisible** | **Boolean** | Specifies whether or not the group is visible to Normal Users. Invisible groups exist to specify levels of access to Userfiles, DataProviders and Bourreaux. | [optional] |

## Example

```ruby
require 'cbrain_client'

instance = CbrainClient::Group.new(
  id: null,
  name: null,
  description: null,
  type: null,
  site_id: null,
  invisible: null
)
```

