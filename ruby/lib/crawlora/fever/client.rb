require "json"
require "net/http"
require "uri"

module Crawlora
  module Fever
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"fever-cities": {"bodyParam": null, "bodyRequired": false, "id": "fever-cities", "method": "GET", "params": [{"description": "City search text, e.g. new york", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "new york"}, {"description": "Locale for results, defaults to en-US", "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}], "path": "/fever/cities", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "fever-feed": {"bodyParam": null, "bodyRequired": false, "id": "fever-feed", "method": "GET", "params": [{"description": "Fever city code, e.g. NYC", "in": "query", "name": "city_code", "required": true, "type": "string", "x-example": "NYC"}, {"description": "Feed pill id to filter the rows, e.g. foodie; the accepted set is the pills array this endpoint returns", "in": "query", "name": "pill_id", "type": "string", "x-example": "foodie"}], "path": "/fever/feed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_code", "required": true, "type": "string"}, {"in": "query", "name": "pill_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "fever-filters": {"bodyParam": null, "bodyRequired": false, "id": "fever-filters", "method": "GET", "params": [{"description": "Fever city code, e.g. NYC", "in": "query", "name": "city_code", "required": true, "type": "string", "x-example": "NYC"}], "path": "/fever/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_code", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "fever-plan": {"bodyParam": null, "bodyRequired": false, "id": "fever-plan", "method": "GET", "params": [{"description": "Numeric Fever plan id from fever-plans", "in": "query", "name": "plan_id", "required": true, "type": "integer", "x-example": 431445}], "path": "/fever/plan", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "plan_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "fever-plan-places": {"bodyParam": null, "bodyRequired": false, "id": "fever-plan-places", "method": "GET", "params": [{"description": "Numeric Fever plan id from fever-plans", "in": "query", "name": "plan_id", "required": true, "type": "integer", "x-example": 431445}], "path": "/fever/plan-places", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "plan_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "fever-plan-similar": {"bodyParam": null, "bodyRequired": false, "id": "fever-plan-similar", "method": "GET", "params": [{"description": "Numeric Fever plan id from fever-plans", "in": "query", "name": "plan_id", "required": true, "type": "integer", "x-example": 431445}, {"description": "Fever city code that scopes the related plans, e.g. NYC", "in": "query", "name": "city_code", "required": true, "type": "string", "x-example": "NYC"}], "path": "/fever/plan-similar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "plan_id", "required": true, "type": "integer"}, {"in": "query", "name": "city_code", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "fever-plans": {"bodyParam": null, "bodyRequired": false, "id": "fever-plans", "method": "GET", "params": [{"description": "Fever city code, e.g. NYC", "in": "query", "name": "city_code", "required": true, "type": "string", "x-example": "NYC"}, {"description": "Free-text query; empty means no keyword filter", "in": "query", "name": "query", "type": "string", "x-example": "jazz"}, {"description": "Response language for the search index, defaults to en", "in": "query", "name": "locale", "type": "string", "x-example": "en"}, {"description": "Latitude of the search centre; supply with longitude. Defaults to the city's own centre", "in": "query", "name": "latitude", "type": "number", "x-example": 40.736009}, {"description": "Longitude of the search centre; supply with latitude", "in": "query", "name": "longitude", "type": "number", "x-example": -73.984188}, {"description": "1-based page number, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Plans per page, defaults to 20, maximum 100", "in": "query", "name": "page_size", "type": "integer", "x-example": 20}, {"description": "Fever category id from fever-filters, e.g. 1040", "in": "query", "name": "whatplanfilter_id", "type": "string", "x-example": "1040"}, {"description": "Earliest session date in epoch SECONDS; required when date_end is set", "in": "query", "name": "date_start", "type": "integer", "x-example": 1794096000}, {"description": "Latest session date in epoch SECONDS; only with date_start", "in": "query", "name": "date_end", "type": "integer", "x-example": 1796688000}, {"description": "Result ordering", "enum": ["popularity", "price", "rating", "closest_session", "distance", "random", "id"], "in": "query", "name": "sort_type", "type": "string", "x-example": "popularity"}, {"description": "North-east corner latitude of a map bounding box; set all four box corners together", "in": "query", "name": "ne_lat", "type": "number", "x-example": 40.8}, {"description": "North-east corner longitude of the map bounding box", "in": "query", "name": "ne_lng", "type": "number", "x-example": -73.93}, {"description": "South-west corner latitude of the map bounding box", "in": "query", "name": "sw_lat", "type": "number", "x-example": 40.7}, {"description": "South-west corner longitude of the map bounding box", "in": "query", "name": "sw_lng", "type": "number", "x-example": -74.02}], "path": "/fever/plans", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_code", "required": true, "type": "string"}, {"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "latitude", "type": "number"}, {"in": "query", "name": "longitude", "type": "number"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"in": "query", "name": "whatplanfilter_id", "type": "string"}, {"in": "query", "name": "date_start", "type": "integer"}, {"in": "query", "name": "date_end", "type": "integer"}, {"enum": ["popularity", "price", "rating", "closest_session", "distance", "random", "id"], "in": "query", "name": "sort_type", "type": "string"}, {"in": "query", "name": "ne_lat", "type": "number"}, {"in": "query", "name": "ne_lng", "type": "number"}, {"in": "query", "name": "sw_lat", "type": "number"}, {"in": "query", "name": "sw_lng", "type": "number"}], "security": ["ApiKeyAuth"]}, "fever-top-cities": {"bodyParam": null, "bodyRequired": false, "id": "fever-top-cities", "method": "GET", "params": [], "path": "/fever/top-cities", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["fever-cities", "fever-feed", "fever-filters", "fever-plan", "fever-plan-places", "fever-plan-similar", "fever-plans", "fever-top-cities"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-fever-ruby/0.2.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('cities') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fever-cities', params, response_type: response_type)
      end
      define_method('feed') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fever-feed', params, response_type: response_type)
      end
      define_method('filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fever-filters', params, response_type: response_type)
      end
      define_method('plan') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fever-plan', params, response_type: response_type)
      end
      define_method('plan_places') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fever-plan-places', params, response_type: response_type)
      end
      define_method('plan_similar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fever-plan-similar', params, response_type: response_type)
      end
      define_method('plans') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fever-plans', params, response_type: response_type)
      end
      define_method('top_cities') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fever-top-cities', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
