# UserModReqUser


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**login** | **str** |  | [optional] 
**password** | **str** |  | [optional] 
**password_confirmation** | **str** |  | [optional] 
**full_name** | **str** |  | [optional] 
**email** | **str** |  | [optional] 
**city** | **str** |  | [optional] 
**country** | **str** |  | [optional] 
**time_zone** | **str** |  | [optional] 
**type** | **str** |  | [optional] [default to 'NormalUser']
**site_id** | **int** |  | [optional] 
**account_locked** | **bool** |  | [optional] 
**group_ids** | **List[int]** |  | [optional] 
**access_profile_ids** | **List[int]** |  | [optional] 

## Example

```python
from cbrain_api.models.user_mod_req_user import UserModReqUser

# TODO update the JSON string below
json = "{}"
# create an instance of UserModReqUser from a JSON string
user_mod_req_user_instance = UserModReqUser.from_json(json)
# print the JSON string representation of the object
print(UserModReqUser.to_json())

# convert the object into a dict
user_mod_req_user_dict = user_mod_req_user_instance.to_dict()
# create an instance of UserModReqUser from a dict
user_mod_req_user_from_dict = UserModReqUser.from_dict(user_mod_req_user_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


