# UpdateTagPutRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tag** | [**UpdateTagPutRequestTag**](UpdateTagPutRequestTag.md) |  | 

## Example

```python
from cbrain_api.models.update_tag_put_request import UpdateTagPutRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateTagPutRequest from a JSON string
update_tag_put_request_instance = UpdateTagPutRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateTagPutRequest.to_json())

# convert the object into a dict
update_tag_put_request_dict = update_tag_put_request_instance.to_dict()
# create an instance of UpdateTagPutRequest from a dict
update_tag_put_request_from_dict = UpdateTagPutRequest.from_dict(update_tag_put_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


