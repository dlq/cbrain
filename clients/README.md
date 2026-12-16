# CBRAIN 8 API clients

These packages are generated from the [CBRAIN 8.0.0 OpenAPI specification](../BrainPortal/public/swagger/cbrain-8.0.0-openapi.yaml).

| Language | Package | Documentation |
| --- | --- | --- |
| PHP | `aces/cbrain-php-client` (`Swagger\\Client`) | [PHP examples and endpoint reference](php/README.md) |
| Python | `cbrain_api` | [Python examples and endpoint reference](python/README.md) |
| Ruby | `cbrain_client` (`CbrainClient`) | [Ruby examples and endpoint reference](ruby/README.md) |

## Regenerate

Run `./clients/generate.sh` from the repository root with Docker available. Set
`CONTAINER_ENGINE=container` to use Apple Container. The script uses OpenAPI
Generator 7.17.0 and replaces the files in the three generated package
directories. Keep handwritten changes outside those directories.

## Test against a portal

Set `CBRAIN_URL` to the portal base URL, and set `CBRAIN_LOGIN` and
`CBRAIN_PASSWORD` for a disposable test account. The smoke tests log in, check
that a request without a token returns 401, create a tag with the query token,
read it with the Authorization header, and delete the tag and session. They
request JSON explicitly for operations that return an empty response.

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
