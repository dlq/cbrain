# CBRAIN 8 API clients

These packages are generated from the [CBRAIN 8.0.0 OpenAPI specification](../BrainPortal/public/swagger/cbrain-8.0.0-openapi.yaml).

| Language | Package | Documentation |
| --- | --- | --- |
| PHP | `aces/cbrain-php-client` (`Swagger\\Client`) | [PHP examples and endpoint reference](php/README.md) |
| Python | `cbrain_api` | [Python examples and endpoint reference](python/README.md) |
| Ruby | `cbrain_client` (`CbrainClient`) | [Ruby examples and endpoint reference](ruby/README.md) |

## Compatibility aliases

The generated API classes expose compatibility aliases for the previous
PHP and Python 6.2.0.1 clients and Ruby 7.0.0 gem. For example, PHP
`sessionPost` and `tagsIdGet` forward to `postSession` and `getTag`.
The corresponding Python and Ruby aliases are `session_post` and
`tags_id_get`. The compatibility aliases are marked in the generated
source, and [the alias list](compat/operations.txt) maps each old name to
its v8 equivalent. PHP uses camelCase for the names in that list.

The aliases use v8 request and response schemas. They account for the
old tag wrappers and group update arguments, and Python accepts the old
`cbrain_api_token` configuration key. The v8 runtime requirements still
apply. Python aliases use the synchronous client and require the v8
response models. Pass `async_req=False` or omit it.

## Regenerate

Run `./clients/generate.sh` from the repository root with Docker and Python 3.9 or newer available. Set
`CONTAINER_ENGINE=container` to use Apple Container. The script uses OpenAPI
Generator 7.17.0 and replaces the files in the three generated package
directories. Keep handwritten changes outside those directories.

## Test against a portal

Set `CBRAIN_URL` to the portal base URL, and set `CBRAIN_LOGIN` and
`CBRAIN_PASSWORD` for a disposable test account. The smoke tests log in, check
that a request without a token returns 401, create a tag with the query token,
read it with the Authorization header, and delete the tag and session. They
also exercise the compatibility aliases with login, tag writes and reads,
and cleanup. The clients request JSON by default for operations with no response body.

Run these commands from this directory with PHP and Composer, Python, and Ruby
installed. Use an isolated Python environment and Ruby gem home.

```sh
composer --working-dir=php install --no-dev
php smoke/php.php

python -m pip install ./python
python smoke/python.py

(cd ruby && gem build cbrain_client.gemspec --output /tmp/cbrain_client-8.0.0.gem)
gem install /tmp/cbrain_client-8.0.0.gem
ruby smoke/ruby.rb
```
