# OpenAPIClient-php

API for interacting with the CBRAIN Platform

For more information, please visit [https://github.com/aces/cbrain](https://github.com/aces/cbrain).

## Installation & Usage

### Requirements

PHP 8.1 and later.

### Composer

To install the bindings via [Composer](https://getcomposer.org/), add the following to `composer.json`:

```json
{
  "repositories": [
    {
      "type": "vcs",
      "url": "https://github.com/aces/cbrain-php-client.git"
    }
  ],
  "require": {
    "aces/cbrain-php-client": "*@dev"
  }
}
```

Then run `composer install`

### Manual Installation

Download the files and include `autoload.php`:

```php
<?php
require_once('/path/to/OpenAPIClient-php/vendor/autoload.php');
```

## Getting Started

Please follow the [installation procedure](#installation--usage) and then run the following:

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');



// Configure API key authorization: BrainPortalSessionHeader
$config = Swagger\Client\Configuration::getDefaultConfiguration()->setApiKey('Authorization', 'YOUR_API_KEY');
// Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
// $config = Swagger\Client\Configuration::getDefaultConfiguration()->setApiKeyPrefix('Authorization', 'Bearer');

// Configure API key authorization: BrainPortalSession
$config = Swagger\Client\Configuration::getDefaultConfiguration()->setApiKey('cbrain_api_token', 'YOUR_API_KEY');
// Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
// $config = Swagger\Client\Configuration::getDefaultConfiguration()->setApiKeyPrefix('cbrain_api_token', 'Bearer');


$apiInstance = new Swagger\Client\Api\BourreauxApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$page = 56; // int | Page number when paginating. See also the per_page parameter
$per_page = 56; // int | Size of each page when paginating. See also the page parameter

try {
    $result = $apiInstance->getBourreaux($page, $per_page);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling BourreauxApi->getBourreaux: ', $e->getMessage(), PHP_EOL;
}

```

## API Endpoints

All URIs are relative to *http://localhost*

Class | Method | HTTP request | Description
------------ | ------------- | ------------- | -------------
*BourreauxApi* | [**getBourreaux**](docs/Api/BourreauxApi.md#getbourreaux) | **GET** /bourreaux | Get a list of the Bourreaux available to be used by the current user.
*BourreauxApi* | [**getBourreauxId**](docs/Api/BourreauxApi.md#getbourreauxid) | **GET** /bourreaux/{id} | Get information about a Bourreau.
*DataProvidersApi* | [**getDataProviders**](docs/Api/DataProvidersApi.md#getdataproviders) | **GET** /data_providers | Get a list of the Data Providers available to the current user.
*DataProvidersApi* | [**getDataProvidersId**](docs/Api/DataProvidersApi.md#getdataprovidersid) | **GET** /data_providers/{id} | Get information on a particular Data Provider.
*DataProvidersApi* | [**getDataProvidersIdBrowse**](docs/Api/DataProvidersApi.md#getdataprovidersidbrowse) | **GET** /data_providers/{id}/browse | List the files on a Data Provider.
*DataProvidersApi* | [**getDataProvidersIdIsAlive**](docs/Api/DataProvidersApi.md#getdataprovidersidisalive) | **GET** /data_providers/{id}/is_alive | Pings a Data Provider to check if it is running.
*DataProvidersApi* | [**postDataProvidersIdDelete**](docs/Api/DataProvidersApi.md#postdataprovidersiddelete) | **POST** /data_providers/{id}/delete | Deletes unregistered files from a CBRAIN Data provider.
*DataProvidersApi* | [**postDataProvidersIdRegister**](docs/Api/DataProvidersApi.md#postdataprovidersidregister) | **POST** /data_providers/{id}/register | Registers a file as a Userfile in CBRAIN.
*DataProvidersApi* | [**postDataProvidersIdUnregister**](docs/Api/DataProvidersApi.md#postdataprovidersidunregister) | **POST** /data_providers/{id}/unregister | Unregisters files as Userfile in CBRAIN.
*GroupsApi* | [**deleteGroupsId**](docs/Api/GroupsApi.md#deletegroupsid) | **DELETE** /groups/{id} | Deletes a Group (project).
*GroupsApi* | [**getGroups**](docs/Api/GroupsApi.md#getgroups) | **GET** /groups | Get a list of the Groups (projects) available to the current user.
*GroupsApi* | [**getGroupsId**](docs/Api/GroupsApi.md#getgroupsid) | **GET** /groups/{id} | Get information on a Group (project).
*GroupsApi* | [**postGroups**](docs/Api/GroupsApi.md#postgroups) | **POST** /groups | Creates a new Group.
*GroupsApi* | [**putGroupsId**](docs/Api/GroupsApi.md#putgroupsid) | **PUT** /groups/{id} | Update the properties of a Group (project).
*SessionsApi* | [**deleteSession**](docs/Api/SessionsApi.md#deletesession) | **DELETE** /session | Destroy the current session
*SessionsApi* | [**getSession**](docs/Api/SessionsApi.md#getsession) | **GET** /session | Get session information
*SessionsApi* | [**postSession**](docs/Api/SessionsApi.md#postsession) | **POST** /session | Create a new session
*TagsApi* | [**createTag**](docs/Api/TagsApi.md#createtag) | **POST** /tags | Create a tag
*TagsApi* | [**deleteTag**](docs/Api/TagsApi.md#deletetag) | **DELETE** /tags/{id} | Delete a tag
*TagsApi* | [**getTag**](docs/Api/TagsApi.md#gettag) | **GET** /tags/{id} | Get a tag by ID
*TagsApi* | [**listTags**](docs/Api/TagsApi.md#listtags) | **GET** /tags | List tags
*TagsApi* | [**updateTagPatch**](docs/Api/TagsApi.md#updatetagpatch) | **PATCH** /tags/{id} | Update a tag
*TagsApi* | [**updateTagPut**](docs/Api/TagsApi.md#updatetagput) | **PUT** /tags/{id} | Update a tag
*TasksApi* | [**getTasks**](docs/Api/TasksApi.md#gettasks) | **GET** /tasks | Get the list of Tasks.
*TasksApi* | [**getTasksId**](docs/Api/TasksApi.md#gettasksid) | **GET** /tasks/{id} | Get information on a Task.
*TasksApi* | [**postTasks**](docs/Api/TasksApi.md#posttasks) | **POST** /tasks | Create a new Task.
*TasksApi* | [**postTasksOperation**](docs/Api/TasksApi.md#posttasksoperation) | **POST** /tasks/operation | Control and apply operation to a set of tasks
*ToolConfigsApi* | [**getToolConfigs**](docs/Api/ToolConfigsApi.md#gettoolconfigs) | **GET** /tool_configs | Get a list of tool versions installed.
*ToolConfigsApi* | [**getToolConfigsId**](docs/Api/ToolConfigsApi.md#gettoolconfigsid) | **GET** /tool_configs/{id} | Get information about a particular tool configuration
*ToolsApi* | [**getTools**](docs/Api/ToolsApi.md#gettools) | **GET** /tools | Get the list of Tools.
*UserfilesApi* | [**deleteUserfilesDeleteFiles**](docs/Api/UserfilesApi.md#deleteuserfilesdeletefiles) | **DELETE** /userfiles/delete_files | Delete several files that have been registered as Userfiles
*UserfilesApi* | [**getUserfiles**](docs/Api/UserfilesApi.md#getuserfiles) | **GET** /userfiles | List of the Userfiles accessible to the current user.
*UserfilesApi* | [**getUserfilesId**](docs/Api/UserfilesApi.md#getuserfilesid) | **GET** /userfiles/{id} | Get information on a Userfile.
*UserfilesApi* | [**getUserfilesIdContent**](docs/Api/UserfilesApi.md#getuserfilesidcontent) | **GET** /userfiles/{id}/content | Get the content of a Userfile
*UserfilesApi* | [**postUserfiles**](docs/Api/UserfilesApi.md#postuserfiles) | **POST** /userfiles | Creates a new Userfile and upload its content.
*UserfilesApi* | [**postUserfilesChangeProvider**](docs/Api/UserfilesApi.md#postuserfileschangeprovider) | **POST** /userfiles/change_provider | Moves the Userfiles from their current Data Provider to a new one.
*UserfilesApi* | [**postUserfilesCompress**](docs/Api/UserfilesApi.md#postuserfilescompress) | **POST** /userfiles/compress | Compresses many Userfiles each into their own GZIP archive.
*UserfilesApi* | [**postUserfilesDownload**](docs/Api/UserfilesApi.md#postuserfilesdownload) | **POST** /userfiles/download | Download several files
*UserfilesApi* | [**postUserfilesSyncMultiple**](docs/Api/UserfilesApi.md#postuserfilessyncmultiple) | **POST** /userfiles/sync_multiple | Syncs Userfiles to the local Data Providers cache.
*UserfilesApi* | [**postUserfilesUncompress**](docs/Api/UserfilesApi.md#postuserfilesuncompress) | **POST** /userfiles/uncompress | Uncompresses many Userfiles.
*UserfilesApi* | [**putUserfilesId**](docs/Api/UserfilesApi.md#putuserfilesid) | **PUT** /userfiles/{id} | Update information on a Userfile.
*UsersApi* | [**deleteUsersId**](docs/Api/UsersApi.md#deleteusersid) | **DELETE** /users/{id} | Deletes a CBRAIN user
*UsersApi* | [**getUsers**](docs/Api/UsersApi.md#getusers) | **GET** /users | List users visible to a site manager or administrator
*UsersApi* | [**getUsersId**](docs/Api/UsersApi.md#getusersid) | **GET** /users/{id} | Returns information about a user
*UsersApi* | [**patchUsersId**](docs/Api/UsersApi.md#patchusersid) | **PATCH** /users/{id} | Update information about a user
*UsersApi* | [**postUsers**](docs/Api/UsersApi.md#postusers) | **POST** /users | Create a new user in CBRAIN. Only available to admins.

## Models

- [BatchTaskModReq](docs/Model/BatchTaskModReq.md)
- [Bourreau](docs/Model/Bourreau.md)
- [CbrainTask](docs/Model/CbrainTask.md)
- [CbrainTaskModReq](docs/Model/CbrainTaskModReq.md)
- [CreateTagRequest](docs/Model/CreateTagRequest.md)
- [CreateTagRequestTag](docs/Model/CreateTagRequestTag.md)
- [DataProvider](docs/Model/DataProvider.md)
- [FileInfo](docs/Model/FileInfo.md)
- [Group](docs/Model/Group.md)
- [GroupModReq](docs/Model/GroupModReq.md)
- [GroupModReqGroup](docs/Model/GroupModReqGroup.md)
- [MultiRegistrationModReq](docs/Model/MultiRegistrationModReq.md)
- [MultiUserfilesModReq](docs/Model/MultiUserfilesModReq.md)
- [RegistrationInfo](docs/Model/RegistrationInfo.md)
- [SessionInfo](docs/Model/SessionInfo.md)
- [Tag](docs/Model/Tag.md)
- [TagModReq](docs/Model/TagModReq.md)
- [Tool](docs/Model/Tool.md)
- [ToolConfig](docs/Model/ToolConfig.md)
- [UpdateTagPutRequest](docs/Model/UpdateTagPutRequest.md)
- [UpdateTagPutRequestTag](docs/Model/UpdateTagPutRequestTag.md)
- [User](docs/Model/User.md)
- [UserModReq](docs/Model/UserModReq.md)
- [UserModReqUser](docs/Model/UserModReqUser.md)
- [UserWithPublicKey](docs/Model/UserWithPublicKey.md)
- [Userfile](docs/Model/Userfile.md)
- [UserfileModReq](docs/Model/UserfileModReq.md)

## Authorization

Authentication schemes defined for the API:
### BrainPortalSession

- **Type**: API key
- **API key parameter name**: cbrain_api_token
- **Location**: URL query string


### BrainPortalSessionHeader

- **Type**: API key
- **API key parameter name**: Authorization
- **Location**: HTTP header


## Tests

To run the tests, use:

```bash
composer install
vendor/bin/phpunit
```

## Author



## About this package

This PHP package is automatically generated by the [OpenAPI Generator](https://openapi-generator.tech) project:

- API version: `8.0.0`
    - Package version: `8.0.0`
    - Generator version: `7.17.0`
- Build package: `org.openapitools.codegen.languages.PhpClientCodegen`
