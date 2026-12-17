# # UserWithPublicKey

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | Unique numerical ID for the user. | [optional]
**login** | **string** | UNIX-style username. | [optional]
**full_name** | **string** | Full name of the user. | [optional]
**email** | **string** | email address of the user. | [optional]
**type** | **string** | Classification of user permission level | [optional]
**site_id** | **int** | ID of the site affiliation for the user. | [optional]
**time_zone** | **string** | time-zone (should make it this an enum) | [optional]
**city** | **string** | city where the user is located | [optional]
**last_connected_at** | **\DateTime** | time of last connection by the user. (can be empty) | [optional]
**account_locked** | **bool** | Whether or not the account is locked. | [optional]
**public_key** | **string** | The user&#39;s SSH public key. | [optional]

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
