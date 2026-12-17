# frozen_string_literal: true

# TOML front matter for Jekyll 4
#
# Lets a page, layout or collection document start with TOML front matter
# between +++ lines (as Hugo and gitsheets write it) instead of YAML between
# --- lines:
#
#     +++
#     title = "Bus shelters"
#     category = ["Transportation"]
#     +++
#
# Files with YAML front matter are read exactly as before. The TOML values
# become the page's data, so layouts, defaults and permalinks work unchanged.
# Needs the `tomlrb` gem in the Gemfile. Self-contained: copy this one file
# into any site's _plugins/ folder.

require "date"
require "tomlrb"

module TomlFrontMatter
  OPENER = %r!\A\+\+\+[ \t]*\r?\n!.freeze
  BLOCK = %r!\A\+\+\+[ \t]*\r?\n(.*?)^\+\+\+[ \t]*\r?$\n?!m.freeze

  # Returns [data, body] when text starts with TOML front matter, else nil.
  def self.split(text)
    match = BLOCK.match(text) or return
    [liquid_safe(Tomlrb.parse(match[1])), match.post_match]
  end

  # tomlrb returns its own classes for dates without a time zone; Liquid
  # only knows Ruby's Date and Time, so convert those (recursively).
  def self.liquid_safe(value)
    case value
    when Hash then value.transform_values { |v| liquid_safe(v) }
    when Array then value.map { |v| liquid_safe(v) }
    when Tomlrb::LocalDate then Date.parse(value.to_s)
    when Tomlrb::LocalDateTime then value.to_time
    when Tomlrb::LocalTime then value.to_s
    else value
    end
  end

  # Jekyll treats a file as a page or document (not a static file to copy)
  # only if its first line is "---". Accept "+++" too.
  module HeaderCheck
    def has_yaml_header?(file)
      super || File.open(file, "rb", &:readline).match?(OPENER)
    rescue EOFError
      false
    end
  end

  # Collection documents (e.g. _datasets/*.md). Errors raised here go through
  # Jekyll's own error handling, so `strict_front_matter: true` still fails
  # the build on bad TOML.
  module DocumentReader
    private def read_content(**opts)
      super
      data, body = TomlFrontMatter.split(content)
      return unless data

      self.content = body
      merge_data!(data, :source => "TOML front matter")
    end
  end

  # Pages and layouts.
  module ConvertibleReader
    def read_yaml(base, name, opts = {})
      super
      data, body = TomlFrontMatter.split(content)
      return self.data unless data

      self.content = body
      self.data = data
    end
  end
end

Jekyll::Utils.singleton_class.prepend(TomlFrontMatter::HeaderCheck)
Jekyll::Document.prepend(TomlFrontMatter::DocumentReader)
Jekyll::Convertible.prepend(TomlFrontMatter::ConvertibleReader)
