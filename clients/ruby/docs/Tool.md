# CbrainClient::Tool

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | Unique identifier for the Tool. | [optional] |
| **name** | **String** | Name of the Tool. | [optional] |
| **user_id** | **Integer** | Creator of the Tool. | [optional] |
| **group_id** | **Integer** | Group that has access to the Tool. | [optional] |
| **category** | **String** | Category of the Tool | [optional] |
| **description** | **String** | Description of the Tool. | [optional] |
| **url** | **String** | URL of the website that describes the Tool and possibly has code for the Tool. | [optional] |

## Example

```ruby
require 'cbrain_client'

instance = CbrainClient::Tool.new(
  id: null,
  name: null,
  user_id: null,
  group_id: null,
  category: null,
  description: null,
  url: null
)
```

