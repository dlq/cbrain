# UserWithPublicKey


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | Unique numerical ID for the user. | [optional] 
**login** | **str** | UNIX-style username. | [optional] 
**full_name** | **str** | Full name of the user. | [optional] 
**email** | **str** | email address of the user. | [optional] 
**type** | **str** | Classification of user permission level | [optional] 
**site_id** | **int** | ID of the site affiliation for the user. | [optional] 
**time_zone** | **str** | time-zone (should make it this an enum) | [optional] 
**city** | **str** | city where the user is located | [optional] 
**last_connected_at** | **datetime** | time of last connection by the user. (can be empty) | [optional] 
**account_locked** | **bool** | Whether or not the account is locked. | [optional] 
**public_key** | **str** | The user&#39;s SSH public key. | [optional] 

## Example

```python
from cbrain_api.models.user_with_public_key import UserWithPublicKey

# TODO update the JSON string below
json = "{}"
# create an instance of UserWithPublicKey from a JSON string
user_with_public_key_instance = UserWithPublicKey.from_json(json)
# print the JSON string representation of the object
print(UserWithPublicKey.to_json())

# convert the object into a dict
user_with_public_key_dict = user_with_public_key_instance.to_dict()
# create an instance of UserWithPublicKey from a dict
user_with_public_key_from_dict = UserWithPublicKey.from_dict(user_with_public_key_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


