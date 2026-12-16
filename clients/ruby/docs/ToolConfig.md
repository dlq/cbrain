# CbrainClient::ToolConfig

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | Unique numerical ID for the ToolConfig. | [optional] |
| **version_name** | **String** | the version name of the configuration | [optional] |
| **description** | **String** | a description of the configuration | [optional] |
| **tool_id** | **Integer** | the ID of the tool associated with this configuration | [optional] |
| **bourreau_id** | **Integer** | The ID of the execution server where this tool configuration is available. | [optional] |
| **group_id** | **Integer** | the ID of the project controlling access to this ToolConfig | [optional] |
| **ncpus** | **Integer** | A hint at how many CPUs the CBRAIN task will allocate to run this tool configuration | [optional] |

## Example

```ruby
require 'cbrain_client'

instance = CbrainClient::ToolConfig.new(
  id: null,
  version_name: null,
  description: null,
  tool_id: null,
  bourreau_id: null,
  group_id: null,
  ncpus: null
)
```

