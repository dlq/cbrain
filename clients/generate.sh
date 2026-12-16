#!/usr/bin/env bash
set -euo pipefail

clients_dir=$(cd "$(dirname "$0")" && pwd)
spec="$clients_dir/../BrainPortal/public/swagger/cbrain-8.0.0-openapi.yaml"
engine="${CONTAINER_ENGINE:-docker}"
image=docker.io/openapitools/openapi-generator-cli:v7.17.0
output=$(mktemp -d)
trap 'rm -rf "$output"' EXIT

generate() {
  local language=$1
  local options=$2
  local repository=$3

  "$engine" run --rm --user "$(id -u):$(id -g)" \
    -v "$spec:/spec/openapi.yaml:ro" -v "$output:/out" \
    "$image" generate -i /spec/openapi.yaml -g "$language" -o "/out/$language" \
    --git-user-id aces --git-repo-id "$repository" \
    --global-property apiTests=false,modelTests=false \
    --openapi-generator-ignore-list "git_push.sh,.travis.yml,.gitlab-ci.yml" \
    --additional-properties "hideGenerationTimestamp=true,$options"
}

generate php 'composerPackageName=aces/cbrain-php-client,invokerPackage=Swagger\Client,artifactVersion=8.0.0,licenseName=GPL-3.0-only,artifactUrl=https://github.com/aces/cbrain-php-client' cbrain-php-client
generate python 'packageName=cbrain_api,packageVersion=8.0.0' cbrain-python-client
generate ruby 'gemName=cbrain_client,moduleName=CbrainClient,gemVersion=8.0.0,gemLicense=GPL-3.0-only,gemHomepage=https://github.com/aces/cbrain-client-gem' cbrain-client-gem

python3 "$clients_dir/compat/apply.py" "$output"

for language in php python ruby; do
  mkdir -p "$clients_dir/$language"
  rsync -a --delete "$output/$language/" "$clients_dir/$language/"
done
