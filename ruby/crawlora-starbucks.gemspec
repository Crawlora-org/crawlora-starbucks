require_relative "lib/crawlora/starbucks/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-starbucks"
  spec.version = Crawlora::Starbucks::VERSION
  spec.summary = "Starbucks API client for Crawlora (5 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Starbucks API. Access store locations, national menus, product details, and nutrition. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-starbucks", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-starbucks/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
