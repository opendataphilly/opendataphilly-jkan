# frozen_string_literal: true

require 'minitest/autorun'
require 'tempfile'
require 'tmpdir'
require_relative 'validate-datasets'

class DatasetValidationTest < Minitest::Test
  def validate(contents)
    Tempfile.create do |file|
      file.write(contents)
      file.flush
      DatasetValidation.validate(file.path)
    end
  end

  def test_reads_only_front_matter
    text = <<~YAML
      ---
      title: Example
      category: [Environment]
      tags: []
      modified: 2025-01-02
      maintainer: null
      resources:
        - name: Survey
          url: https://example.org
          format: GeoJSON
      ---
      Body: [this is not YAML
    YAML
    assert_empty validate(text.gsub("\n", "\r\n"))
  end

  def test_repeated_fields_cannot_silently_replace_resources
    yaml = <<~YAML
      ---
      title: Example
      category: [Environment]
      resources: []
      resources: [{name: First, name: Last, url: "https://example.org"}]
      ---
    YAML
    assert_equal ['resources must be specified only once', 'resources[0].name must be specified only once'],
                 validate(yaml)
  end

  def test_requires_delimited_mapping
    assert_match(/opening/, validate('body').first)
    assert_match(/closing/, validate("---\ntitle: Example").first)
    assert_match(/mapping/, validate("---\n- item\n---").first)
    assert_match(/line 3/, validate("---\ntitle: Example\n  - broken: [\n---").first)
  end

  def test_category_must_name_at_least_one_category
    [nil, 'Transportation', [], ['  '], [nil], ['Uncategorized']].each do |category|
      assert DatasetValidation.fields('title' => 'Example', 'category' => category).any? { |e| e.field.start_with?('category') }
    end
    assert_includes DatasetValidation.fields('title' => 'Example').map(&:to_s), 'category must be a nonempty list of categories'
  end

  def test_changed_dataset_only_inherits_existing_problems
    Dir.mktmpdir do |dir|
      Dir.chdir(dir) do
        path = 'example.md'
        original = "---\ntitle: Original\ncategory: [Environment]\ntags: [42]\n---\n"
        File.write(path, original)
        system('git', 'init', '-q', exception: true)
        system('git', 'add', path, exception: true)
        system('git', '-c', 'user.email=test@example.org', '-c', 'user.name=Test', 'commit', '-qm', 'base',
               exception: true)

        File.write(path, original.sub('Original', 'Corrected'))
        assert_empty DatasetValidation.validate(path, 'HEAD')
        refute_empty DatasetValidation.validate(path)
        File.write(path, original.sub('42', 'false'))
        assert_equal ['tags[0] must be a string'], DatasetValidation.validate(path, 'HEAD')
        File.write(path, original.sub('[42]', '['))
        refute_empty DatasetValidation.validate(path, 'HEAD')
      end
    end
  end

  def test_reports_each_invalid_rendering_field
    errors = DatasetValidation.fields('title' => false, 'category' => ['Environment'], 'tags' => 'tag',
                                      'notes' => {}, 'resources' => [42, { 'name' => [], 'format' => 3 }])
    %w[title tags notes resources[0] resources[1].name resources[1].url resources[1].format].each do |field|
      assert errors.any? { |error| error.field == field }, field
    end
    assert_equal ['resources must be a list'], DatasetValidation.resource_errors({}).map(&:to_s)
  end
end
