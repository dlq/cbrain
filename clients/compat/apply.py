"""Add legacy method names to the newly generated clients."""

from collections import defaultdict
from pathlib import Path
import re
import sys

ROOT = Path(sys.argv[1])
COMPAT = Path(__file__).resolve().parent
OPERATIONS = defaultdict(list)
for line in (COMPAT / "operations.txt").read_text().splitlines():
    if line and not line.startswith("#"):
        api, old, new, *languages = line.split()
        OPERATIONS[api].append((old, new, languages))

# Position and names of legacy arguments that changed in the generated API.
CHANGED_ARGUMENTS = {
    "groups_id_put": (1, "group_mod_req", "group", "unwrap_group"),
    "tags_id_put": (1, "tag_mod_req", "update_tag_put_request", "tag_for_update"),
    "tags_post": (0, "tag_mod_req", "create_tag_request", "tag_for_create"),
    "tasks_post": (0, "cbrain_task", "cbrain_task_mod_req", "unchanged"),
}
for operation in OPERATIONS["UserfilesApi"]:
    old, _, _ = operation
    if old.rsplit("_", 1)[0] in {
        "userfiles_change_provider", "userfiles_compress", "userfiles_delete_files",
        "userfiles_download", "userfiles_sync_multiple", "userfiles_uncompress",
    }:
        CHANGED_ARGUMENTS[old] = (0, "multi_userfile_mod_req", "multi_userfiles_mod_req", "unchanged")


def replace_once(source, original, replacement):
    if source.count(original) != 1:
        raise ValueError(f"Could not uniquely locate {original!r} in generated source")
    return source.replace(original, replacement, 1)


def camel_case(name):
    return re.sub(r"_([a-z])", lambda match: match[1].upper(), name)


def php_aliases(path, operations):
    source = path.read_text()
    aliases = []
    for old, new, languages in operations:
        if languages:
            continue
        for suffix in ("", "WithHttpInfo", "Async", "AsyncWithHttpInfo", "Request"):
            legacy = camel_case(old) + suffix
            target = camel_case(new) + suffix
            match = re.search(rf"public function {target}\(([^\n]*)\)", source)
            if not match:
                raise ValueError(f"Missing {target} in {path}")
            signature = match[1]
            arguments = re.findall(r"\$\w+", signature)
            if old in CHANGED_ARGUMENTS:
                index, old_name, new_name, _ = CHANGED_ARGUMENTS[old]
                signature = signature.replace("$" + new_name, "$" + old_name)
                arguments[index] = "$" + old_name
                if old == "groups_id_put":
                    signature = signature.replace("$group_mod_req = null", "$group_mod_req")
                    arguments[index] += "->getGroup()"
            visibility = "protected" if suffix == "Request" else "public"
            aliases.append(
                f"    /** Compatibility alias for {target}(). */\n"
                f"    {visibility} function {legacy}({signature})\n"
                "    {\n"
                f"        return $this->{target}({', '.join(arguments)});\n"
                "    }"
            )
    end = source.rindex("\n}")
    path.write_text(source[:end] + "\n\n" + "\n\n".join(aliases) + source[end:])


def python_aliases(path, operations):
    source = path.read_text()
    helpers = {"legacy_alias"}
    aliases = []
    for old, new, languages in operations:
        if languages:
            continue
        for suffix in ("", "_with_http_info"):
            target = new + suffix
            if f"    def {target}(" not in source:
                raise ValueError(f"Missing {target} in {path}")
            options = []
            if old in CHANGED_ARGUMENTS:
                index, old_name, new_name, convert = CHANGED_ARGUMENTS[old]
                helpers.add(convert)
                options.append(f"argument=({index}, {old_name!r}, {new_name!r}, {convert})")
            if suffix:
                options.append("with_http_info=True")
            arguments = ", ".join([target, *options])
            aliases.append(f"    {old}{suffix} = legacy_alias({arguments})")
    marker = "from cbrain_api.api_client import ApiClient, RequestSerialized"
    source = replace_once(source, marker, marker + "\nfrom cbrain_api._legacy import " + ", ".join(sorted(helpers)))
    path.write_text(source.rstrip() + "\n\n    # Compatibility aliases for the previous Swagger client.\n" + "\n".join(aliases) + "\n")


def ruby_aliases(path, operations):
    source = path.read_text()
    aliases = ["    # Compatibility aliases for the previous Swagger client."]
    for old, new, _ in operations:
        for suffix in ("", "_with_http_info"):
            legacy, target = old + suffix, new + suffix
            if f"    def {target}(" not in source:
                raise ValueError(f"Missing {target} in {path}")
            if old == "groups_id_put":
                aliases.extend([
                    f"    def {legacy}(id, group_mod_req, opts = {{}})",
                    f"      {target}(id, opts.merge(group: group_mod_req.group))",
                    "    end",
                ])
            else:
                aliases.append(f"    alias_method :{legacy}, :{target}")
    end = source.rindex("\n  end\nend")
    path.write_text(source[:end].rstrip() + "\n\n" + "\n".join(aliases) + source[end:])


# The previous clients requested JSON even for operations with empty responses.
# Preserve Rails' API response for those requests when no Accept header is set.
php_headers = ROOT / "php/lib/HeaderSelector.php"
php_headers.write_text(replace_once(
    php_headers.read_text(),
    "        if (count($accept) === 0) {\n            return null;",
    "        if (count($accept) === 0) {\n            return 'application/json';",
))

ruby_client = ROOT / "ruby/lib/cbrain_client/api_client.rb"
ruby_client.write_text(replace_once(
    ruby_client.read_text(),
    "      header_params = @default_headers.merge(opts[:header_params] || {})",
    "      header_params = @default_headers.merge(opts[:header_params] || {})\n"
    "      header_params['Accept'] ||= 'application/json'",
))

python = ROOT / "python/cbrain_api"
python_client = python / "api_client.py"
python_client.write_text(replace_once(
    python_client.read_text(),
    "        header_params.update(self.default_headers)",
    "        header_params.update(self.default_headers)\n"
    "        header_params.setdefault('Accept', 'application/json')",
))
(python / "_legacy.py").write_text((COMPAT / "python.py").read_text())
configuration = python / "configuration.py"
source = configuration.read_text()
source = replace_once(
    source,
    "        if 'BrainPortalSession' in self.api_key:",
    "        # Compatibility with the previous client's token configuration key.\n"
    "        query_key = 'BrainPortalSession' if 'BrainPortalSession' in self.api_key else 'cbrain_api_token'\n"
    "        if query_key in self.api_key:",
)
source = replace_once(source, "                    'BrainPortalSession',\n", "                    query_key,\n")
configuration.write_text(source)

for field, legacy_type in (("tag", "Tag"), ("group", "Group")):
    path = python / "models" / f"{field}_mod_req.py"
    source = path.read_text()
    source = replace_once(
        source,
        "from pydantic import BaseModel, ConfigDict",
        "from pydantic import BaseModel, ConfigDict, field_validator",
    )
    source = replace_once(
        source,
        "from typing_extensions import Self",
        f"from typing_extensions import Self\nfrom cbrain_api.models.{field} import {legacy_type}",
    )
    source = replace_once(
        source,
        "    def to_str(self) -> str:",
        f"    @field_validator({field!r}, mode='before')\n"
        "    @classmethod\n"
        f"    def accept_legacy_{field}(cls, value):\n"
        f"        if isinstance(value, {legacy_type}):\n"
        "            return value.model_dump(exclude_unset=True)\n"
        "        return value\n\n"
        "    def to_str(self) -> str:",
    )
    path.write_text(source)

for api, operations in OPERATIONS.items():
    snake = re.sub(r"(?<!^)(?=[A-Z])", "_", api.removesuffix("Api")).lower() + "_api"
    php_aliases(ROOT / "php/lib/Api" / f"{api}.php", operations)
    python_aliases(python / "api" / f"{snake}.py", operations)
    ruby_aliases(ROOT / "ruby/lib/cbrain_client/api" / f"{snake}.rb", operations)
