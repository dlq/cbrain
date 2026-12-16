"""Adapters for compatibility aliases from the previous Swagger client."""

from functools import wraps

from cbrain_api.models.create_tag_request import CreateTagRequest
from cbrain_api.models.update_tag_put_request import UpdateTagPutRequest


def legacy_alias(method, *, argument=None, with_http_info=False):
    """Forward a legacy method name and argument to its v8 implementation."""
    @wraps(method)
    def call(self, *args, **kwargs):
        if kwargs.pop("async_req", False):
            raise TypeError("The v8 Python client uses synchronous calls")
        data_only = kwargs.pop("_return_http_data_only", not with_http_info)

        if argument:
            index, old_name, new_name, convert = argument
            if old_name in kwargs:
                kwargs[new_name] = convert(kwargs.pop(old_name))
            elif len(args) > index:
                args = args[:index] + (convert(args[index]),) + args[index + 1:]

        result = method(self, *args, **kwargs)
        if with_http_info:
            return result.data if data_only else (result.data, result.status_code, result.headers)
        return result

    call.__doc__ = f"Compatibility alias for {method.__name__}."
    return call


def tag_for_create(request):
    return CreateTagRequest.model_validate(request.to_dict())


def tag_for_update(request):
    return UpdateTagPutRequest.model_validate(request.to_dict())


def unwrap_group(request):
    return request.group


def unchanged(value):
    return value
