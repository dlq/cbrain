import os
from uuid import uuid4

from cbrain_api import ApiClient, Configuration, SessionsApi, TagsApi
from cbrain_api.exceptions import UnauthorizedException
from cbrain_api.models import CreateTagRequest, CreateTagRequestTag, Tag, TagModReq

host = os.environ["CBRAIN_URL"]
with ApiClient(Configuration(host=host)) as anonymous:
    session = SessionsApi(anonymous).post_session(
        os.environ["CBRAIN_LOGIN"], os.environ["CBRAIN_PASSWORD"]
    )
    token = session.cbrain_api_token
    if not token:
        raise RuntimeError("Login did not return a token")
    try:
        TagsApi(anonymous).list_tags()
    except UnauthorizedException:
        pass
    else:
        raise RuntimeError("Request without a token did not return 401")

    query_config = Configuration(host=host, api_key={"BrainPortalSession": token})
    header_config = Configuration(
        host=host,
        api_key={"BrainPortalSessionHeader": f'Token token="{token}"'},
    )
    with ApiClient(query_config) as query, ApiClient(header_config) as header:
        query_tags = TagsApi(query)
        header_tags = TagsApi(header)
        name = f"sdk-python-{uuid4().hex[:12]}"
        tag = query_tags.create_tag(CreateTagRequest(tag=CreateTagRequestTag(name=name)))
        try:
            if header_tags.get_tag(tag.id).name != name:
                raise RuntimeError("Read did not return the created tag")
        finally:
            query_tags.delete_tag(tag.id)
            SessionsApi(header).delete_session()

print("Python client smoke test passed")

# Exercise the method and configuration names used by the previous client.
with ApiClient(Configuration(host=host)) as anonymous:
    login = SessionsApi(anonymous).session_post(
        os.environ["CBRAIN_LOGIN"], os.environ["CBRAIN_PASSWORD"]
    )

legacy_config = Configuration(host=host, api_key={"cbrain_api_token": login.cbrain_api_token})
with ApiClient(legacy_config) as legacy:
    tags = TagsApi(legacy)
    name = f"legacy-python-{uuid4().hex[:12]}"
    tag = tags.tags_post(tag_mod_req=TagModReq(tag=Tag(name=name)))
    try:
        found, status, _ = tags.tags_id_get_with_http_info(tag.id)
        if status != 200 or found.name != name:
            raise RuntimeError("Compatibility alias did not return the created tag")
        if tag.id not in [entry.id for entry in tags.tags_get(async_req=False)]:
            raise RuntimeError("Compatibility list alias did not return the created tag")
    finally:
        tags.tags_id_delete(tag.id)
        _, status, _ = SessionsApi(legacy).session_delete_with_http_info()
        if status != 200:
            raise RuntimeError("Compatibility logout did not return 200")

print("Python compatibility aliases passed")
