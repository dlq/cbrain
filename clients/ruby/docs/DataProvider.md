# CbrainClient::DataProvider

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | Unique ID for the Data Provider. | [optional] |
| **name** | **String** | Name of the Data Provider. | [optional] |
| **type** | **String** | Type of Data Provider, which usually indicates whether it is a local Data Provider, has a flat internal directory structure, or is meant for file uploading to CBRAIN. | [optional] |
| **user_id** | **Integer** | Creator and owner of the Data Provider. | [optional] |
| **group_id** | **Integer** | ID of the group that has access to this Data Provider. | [optional] |
| **online** | **Boolean** | Boolean variable that indicates whether the system hosting the Data Provider is accessible. | [optional] |
| **read_only** | **Boolean** | Boolean variable that indicates whether the Data Provider can be written to. | [optional] |
| **description** | **String** | Description of the Data Provider. | [optional] |
| **is_browsable** | **Boolean** |  | [optional] |
| **is_fast_syncing** | **Boolean** |  | [optional] |
| **allow_file_owner_change** | **Boolean** |  | [optional] |
| **content_storage_shared_between_users** | **Boolean** |  | [optional] |

## Example

```ruby
require 'cbrain_client'

instance = CbrainClient::DataProvider.new(
  id: null,
  name: null,
  type: null,
  user_id: null,
  group_id: null,
  online: null,
  read_only: null,
  description: null,
  is_browsable: null,
  is_fast_syncing: null,
  allow_file_owner_change: null,
  content_storage_shared_between_users: null
)
```

