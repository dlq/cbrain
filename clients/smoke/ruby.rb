require "cbrain_client"
require "securerandom"
require "uri"

def client(auth = {})
  url = URI(ENV.fetch("CBRAIN_URL"))
  config = CbrainClient::Configuration.new
  config.scheme = url.scheme
  config.host = url.host
  config.host += ":#{url.port}" if url.port != url.default_port
  config.base_path = url.path
  config.api_key = auth
  CbrainClient::ApiClient.new(config)
end

anonymous = client
session = CbrainClient::SessionsApi.new(anonymous).post_session(
  ENV.fetch("CBRAIN_LOGIN"), ENV.fetch("CBRAIN_PASSWORD")
)
token = session.cbrain_api_token
raise "Login did not return a token" if token.to_s.empty?

begin
  CbrainClient::TagsApi.new(anonymous).list_tags
  raise "Request without a token did not return 401"
rescue CbrainClient::ApiError => error
  raise unless error.code == 401
end

query = client("cbrain_api_token" => token)
header = client("Authorization" => %(Token token="#{token}"))
query_tags = CbrainClient::TagsApi.new(query)
header_tags = CbrainClient::TagsApi.new(header)
name = "sdk-ruby-#{SecureRandom.hex(6)}"
tag = query_tags.create_tag(CbrainClient::CreateTagRequest.new(tag: CbrainClient::CreateTagRequestTag.new(name: name)))
begin
  raise "Read did not return the created tag" unless header_tags.get_tag(tag.id).name == name
ensure
  query_tags.delete_tag(tag.id)
  CbrainClient::SessionsApi.new(header).delete_session
end

puts "Ruby client smoke test passed"

# Exercise the method names and tag wrapper used by the previous gem.
login = CbrainClient::SessionsApi.new(client).session_post(
  ENV.fetch("CBRAIN_LOGIN"), ENV.fetch("CBRAIN_PASSWORD")
)
legacy = client("cbrain_api_token" => login.cbrain_api_token)
tags = CbrainClient::TagsApi.new(legacy)
name = "legacy-ruby-#{SecureRandom.hex(6)}"
tag = tags.tags_post(CbrainClient::TagModReq.new(tag: CbrainClient::Tag.new(name: name)))
begin
  found, status, = tags.tags_id_get_with_http_info(tag.id)
  raise "Compatibility alias did not return the created tag" unless status == 200 && found.name == name
  raise "Compatibility list alias did not return the created tag" unless tags.tags_get.any? { |entry| entry.id == tag.id }
ensure
  tags.tags_id_delete(tag.id)
  _, status, = CbrainClient::SessionsApi.new(legacy).session_delete_with_http_info
  raise "Compatibility logout did not return 200" unless status == 200
end

puts "Ruby compatibility aliases passed"
