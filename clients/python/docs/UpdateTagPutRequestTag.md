# UpdateTagPutRequestTag


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**user_id** | **int** |  | [optional] 
**group_id** | **int** |  | [optional] 

## Example

```python
from cbrain_api.models.update_tag_put_request_tag import UpdateTagPutRequestTag

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateTagPutRequestTag from a JSON string
update_tag_put_request_tag_instance = UpdateTagPutRequestTag.from_json(json)
# print the JSON string representation of the object
print(UpdateTagPutRequestTag.to_json())

# convert the object into a dict
update_tag_put_request_tag_dict = update_tag_put_request_tag_instance.to_dict()
# create an instance of UpdateTagPutRequestTag from a dict
update_tag_put_request_tag_from_dict = UpdateTagPutRequestTag.from_dict(update_tag_put_request_tag_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


