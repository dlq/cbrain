import os
from uuid import uuid4

from cbrain_api import ApiClient, Configuration, SessionsApi, TagsApi
from cbrain_api.exceptions import UnauthorizedException
from cbrain_api.models import CreateTagRequest, CreateTagRequestTag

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
            query_tags.delete_tag(tag.id, _headers={"Accept": "application/json"})
            SessionsApi(header).delete_session(_headers={"Accept": "application/json"})

print("Python client smoke test passed")
