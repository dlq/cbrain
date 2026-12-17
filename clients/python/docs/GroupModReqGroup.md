# GroupModReqGroup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**not_assignable** | **bool** |  | [optional] 
**site_id** | **int** |  | [optional] 
**creator_id** | **int** |  | [optional] 
**invisible** | **bool** |  | [optional] 
**track_usage** | **bool** |  | [optional] 
**public** | **bool** |  | [optional] 
**user_ids** | **List[int]** |  | [optional] 

## Example

```python
from cbrain_api.models.group_mod_req_group import GroupModReqGroup

# TODO update the JSON string below
json = "{}"
# create an instance of GroupModReqGroup from a JSON string
group_mod_req_group_instance = GroupModReqGroup.from_json(json)
# print the JSON string representation of the object
print(GroupModReqGroup.to_json())

# convert the object into a dict
group_mod_req_group_dict = group_mod_req_group_instance.to_dict()
# create an instance of GroupModReqGroup from a dict
group_mod_req_group_from_dict = GroupModReqGroup.from_dict(group_mod_req_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


