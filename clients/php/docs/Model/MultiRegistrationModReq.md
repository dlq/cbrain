# # MultiRegistrationModReq

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**basenames** | **string[]** |  | [optional]
**filetypes** | **string[]** | An array containing the filetypes associated with the files to register; each element must be a string containing the cbrain file type, a single dash, and then a repeat of the basename found in the basenames parameters. For example, \&quot;TextFile-abc.txt\&quot; | [optional]
**as_user_id** | **int** | The ID of the user to register files as. | [optional]
**other_group_id** | **int** | The ID of the project controlling access to the registered files. | [optional]
**delete** | **bool** | Specifies to delete the file contents. This is only used during an \&quot;unregister\&quot; action. | [optional] [default to false]

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
