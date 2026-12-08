# frozen_string_literal: true

require_relative "lib/espaco_invisivel/version"

Gem::Specification.new do |spec|
  spec.name = "espaco-invisivel"
  spec.version = EspacoInvisivel::VERSION
  spec.authors = ["Fonte de Letra"]
  spec.email = ["nbkdevs@gmail.com"]
  spec.summary = "Espaço invisível: gere, detecte, revele e remova caracteres invisíveis Unicode."
  spec.description = "Gere Hangul Filler, espaço de largura zero, braille vazio e outros caracteres invisíveis " \
                     "para nicks e bios, e encontre ou remova invisíveis escondidos em textos. Sem dependências."
  spec.homepage = "https://fontedeletra.com/espaco-invisivel/"
  spec.license = "MIT"
  spec.required_ruby_version = ">= 3.0"
  spec.metadata = {
    "homepage_uri" => spec.homepage,
    "source_code_uri" => "https://github.com/nbkdevs/espaco-invisivel/tree/main/ruby",
    "bug_tracker_uri" => "https://github.com/nbkdevs/espaco-invisivel/issues",
    "rubygems_mfa_required" => "true"
  }
  spec.files = Dir["lib/**/*.rb", "exe/*", "README.md", "LICENSE"]
  spec.bindir = "exe"
  spec.executables = ["espaco-invisivel"]
  spec.require_paths = ["lib"]
end
