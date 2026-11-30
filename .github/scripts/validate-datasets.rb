# frozen_string_literal: true

require 'date'
require 'open3'
require 'yaml'

module DatasetValidation
  # Include the rejected value so a changed mistake still fails the comparison with the base.
  Problem = Struct.new(:field, :value, :expected) do
    def to_s
      "#{field} must be #{expected}"
    end
  end
  class InvalidFrontMatter < StandardError; end

  module_function

  def nonblank_string?(value)
    value.is_a?(String) && !value.strip.empty?
  end

  def fields(data)
    errors = []
    title = data['title']
    errors << Problem.new('title', title, 'a nonempty string') unless nonblank_string?(title)
    %w[organization notes schema area_of_interest license maintainer maintainer_email
       maintainer_link maintainer_phone source source_url usage].each do |key|
      value = data[key]
      errors << Problem.new(key, value, 'a string') unless value.nil? || value.is_a?(String)
    end
    %w[created modified metadata_modified].each do |key|
      value = data[key]
      next if value.nil? || [String, Date, Time].any? { |type| value.is_a?(type) }

      errors << Problem.new(key, value, 'a date or string')
    end
    period = data['time_period']
    unless period.nil? || period.is_a?(String) || period.is_a?(Integer)
      errors << Problem.new('time_period', period, 'a string or year')
    end
    if data.key?('published') && ![true, false].include?(data['published'])
      errors << Problem.new('published', data['published'], 'true or false')
    end

    categories = data['category']
    if !categories.is_a?(Array) || categories.empty?
      errors << Problem.new('category', categories, 'a nonempty list of categories')
    else
      categories.each_with_index do |item, i|
        unless nonblank_string?(item) && !item.strip.casecmp?('Uncategorized')
          errors << Problem.new("category[#{i}]", item, 'a named category')
        end
      end
    end
    if data.key?('tags')
      tags = data['tags']
      if tags.is_a?(Array)
        tags.each_with_index do |tag, i|
          errors << Problem.new("tags[#{i}]", tag, 'a string') unless tag.is_a?(String)
        end
      else
        errors << Problem.new('tags', tags, 'a list of strings')
      end
    end
    errors.concat(resource_errors(data['resources'])) if data.key?('resources')
    errors
  end

  def resource_errors(resources)
    return [Problem.new('resources', resources, 'a list')] unless resources.is_a?(Array)

    errors = []
    resources.each_with_index do |resource, i|
      unless resource.is_a?(Hash)
        errors << Problem.new("resources[#{i}]", resource, 'a mapping')
        next
      end
      %w[name url].each do |key|
        value = resource[key]
        errors << Problem.new("resources[#{i}].#{key}", value, 'a nonempty string') unless nonblank_string?(value)
      end
      %w[format description].each do |key|
        value = resource[key]
        errors << Problem.new("resources[#{i}].#{key}", value, 'a string') unless value.nil? || value.is_a?(String)
      end
    end
    errors
  end

  # Psych keeps the last value for repeated keys. Inspect the nodes before that
  # information is lost, including mappings nested inside the resources list.
  def duplicate_keys(node, path, errors)
    case node
    when Psych::Nodes::Mapping
      seen = Hash.new(0)
      node.children.each_slice(2) do |key, value|
        next unless key.is_a?(Psych::Nodes::Scalar)

        field = path.empty? ? key.value : "#{path}.#{key.value}"
        seen[key.value] += 1
        errors << Problem.new(field, seen[key.value], 'specified only once') if seen[key.value] > 1
        duplicate_keys(value, field, errors)
      end
    when Psych::Nodes::Sequence
      node.children.each_with_index { |item, i| duplicate_keys(item, "#{path}[#{i}]", errors) }
    end
  end

  def problems_in(contents)
    lines = contents.lines
    delimiter = /\A---[ \t]*\r?\n?\z/
    raise InvalidFrontMatter, 'expected opening --- on line 1' unless delimiter.match?(lines.shift)

    closing = lines.index { |line| delimiter.match?(line) || /\A\.\.\.[ \t]*\r?\n?\z/.match?(line) }
    raise InvalidFrontMatter, 'missing closing front matter delimiter' unless closing

    # Include the opening line so parser diagnostics use the Markdown file's line numbers.
    yaml = "---\n" + lines.take(closing).join
    data = YAML.safe_load(yaml, permitted_classes: [Date, Time])
    raise InvalidFrontMatter, 'front matter must be a YAML mapping' unless data.is_a?(Hash)

    errors = fields(data)
    duplicate_keys(Psych.parse(yaml).root, '', errors)
    errors
  rescue Psych::Exception, ArgumentError => e
    raise InvalidFrontMatter, e.message
  end

  def validate(path, base = nil)
    return ['expected a regular dataset file'] if File.symlink?(path) || !File.file?(path)

    problems = problems_in(File.read(path, encoding: 'UTF-8'))
    if base && !problems.empty?
      previous, _stderr, status = Open3.capture3('git', 'show', "#{base}:#{path}")
      if status.success?
        begin
          problems -= problems_in(previous)
        rescue InvalidFrontMatter
          # The base has no readable mapping from which to inherit field errors.
        end
      end
    end
    problems.map(&:to_s)
  rescue InvalidFrontMatter, SystemCallError => e
    [e.message]
  end
end

if $PROGRAM_NAME == __FILE__
  base = nil
  paths = if ARGV.first == '--changed-since'
            abort 'usage: --changed-since BASE' unless ARGV.size == 2
            base = ARGV.last
            names, status = Open3.capture2('git', 'diff', '--name-only', '--no-renames', '--diff-filter=AMT',
                                           '-z', base, 'HEAD', '--', ':(glob)_datasets/**/*.md')
            abort 'unable to list changed datasets' unless status.success?
            names.split("\0")
          elsif ARGV.empty?
            Dir['_datasets/**/*.md']
          else
            ARGV
          end

  failed = false
  paths.each do |path|
    DatasetValidation.validate(path, base).each do |message|
      warn "#{path}: #{message}"
      failed = true
    end
  end
  puts "Checked #{paths.size} dataset file(s)."
  exit(failed ? 1 : 0)
end
