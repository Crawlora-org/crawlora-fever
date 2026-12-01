require_relative "lib/crawlora/fever/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-fever"
  spec.version = Crawlora::Fever::VERSION
  spec.summary = "Fever API client for Crawlora (8 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Fever API. Access public event and experience discovery, cities, and venues. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-fever", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-fever/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
