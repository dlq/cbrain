# CreateTagRequestTag


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**user_id** | **int** |  | [optional] 
**group_id** | **int** |  | [optional] 

## Example

```python
from cbrain_api.models.create_tag_request_tag import CreateTagRequestTag

# TODO update the JSON string below
json = "{}"
# create an instance of CreateTagRequestTag from a JSON string
create_tag_request_tag_instance = CreateTagRequestTag.from_json(json)
# print the JSON string representation of the object
print(CreateTagRequestTag.to_json())

# convert the object into a dict
create_tag_request_tag_dict = create_tag_request_tag_instance.to_dict()
# create an instance of CreateTagRequestTag from a dict
create_tag_request_tag_from_dict = CreateTagRequestTag.from_dict(create_tag_request_tag_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


