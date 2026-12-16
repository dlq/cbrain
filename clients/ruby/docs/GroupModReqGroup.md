# CbrainClient::GroupModReqGroup

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **name** | **String** |  | [optional] |
| **description** | **String** |  | [optional] |
| **not_assignable** | **Boolean** |  | [optional] |
| **site_id** | **Integer** |  | [optional] |
| **creator_id** | **Integer** |  | [optional] |
| **invisible** | **Boolean** |  | [optional] |
| **track_usage** | **Boolean** |  | [optional] |
| **public** | **Boolean** |  | [optional] |
| **user_ids** | **Array&lt;Integer&gt;** |  | [optional] |

## Example

```ruby
require 'cbrain_client'

instance = CbrainClient::GroupModReqGroup.new(
  name: null,
  description: null,
  not_assignable: null,
  site_id: null,
  creator_id: null,
  invisible: null,
  track_usage: null,
  public: null,
  user_ids: null
)
```

