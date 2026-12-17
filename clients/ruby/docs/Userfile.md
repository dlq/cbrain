# CbrainClient::Userfile

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** | ID number of the file. | [optional] |
| **name** | **String** | Name of the file that the Userfile represents | [optional] |
| **browse_path** | **String** | The intermediate path of the file, but only on DataProviders that are of type MultiLevel. Otherwise the value is null | [optional] |
| **size** | **Integer** | Number of bytes used to store the file. | [optional] |
| **user_id** | **Integer** | ID of the owner of the file. | [optional] |
| **parent_id** | **Integer** | ID of the parent Userfile, if any exists, or null otherwise. | [optional] |
| **type** | **String** | Type of the file. This is important in determining what tools can be run on the file. The most generic file types, are the Single File, which represents one file, and the File Collection, which represents a directory full of files. | [optional] |
| **group_id** | **Integer** | ID of the group that owns the file, which determines its visibility status. | [optional] |
| **data_provider_id** | **Integer** | ID of the Data Provider that is hosting the persistent copy of the file. It may exist in caches across the systems that make up CBRAIN, as copies of the file are made in order to run scientific programs on them on remote systems. | [optional] |
| **group_writable** | **Boolean** | Boolean variable that specifies whether members of the owner group have access to modify or overwrite the file. | [optional] |
| **num_files** | **Integer** | Number of files that the Userfiles represents. For Single Files, this is always 1. | [optional] |
| **hidden** | **Boolean** | Boolean variable that specifies whether this file is hidden or not in the user interface. | [optional] |
| **immutable** | **Boolean** | Boolean variable that specifies whether any user can modify the contents of the file. | [optional] |
| **archived** | **Boolean** | Boolean variable that specifies whether the file is available, uncompressed, or has been archived. | [optional] |
| **description** | **String** | Description of the file. | [optional] |

## Example

```ruby
require 'cbrain_client'

instance = CbrainClient::Userfile.new(
  id: null,
  name: null,
  browse_path: null,
  size: null,
  user_id: null,
  parent_id: null,
  type: null,
  group_id: null,
  data_provider_id: null,
  group_writable: null,
  num_files: null,
  hidden: null,
  immutable: null,
  archived: null,
  description: null
)
```

