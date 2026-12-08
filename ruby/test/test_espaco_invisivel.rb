# frozen_string_literal: true

$LOAD_PATH.unshift File.expand_path("../lib", __dir__)
require "minitest/autorun"
require "open3"
require "espaco_invisivel"

class TestEspacoInvisivel < Minitest::Test
  def test_gerar
    assert_equal "\u3164", EspacoInvisivel.gerar
    assert_equal "\u2800" * 3, EspacoInvisivel.gerar(3, "braille")
    assert_equal EspacoInvisivel.gerar(2), EspacoInvisivel.generate(2)
  end

  def test_gerar_errors
    assert_raises(EspacoInvisivel::Error) { EspacoInvisivel.gerar(0) }
    assert_raises(EspacoInvisivel::Error) { EspacoInvisivel.gerar(1, "x") }
  end

  def test_detect_reveal_strip
    t = "Oi\u200Bmundo\u3164!\uFEFF"
    assert_equal [[2, "U+200B", "ZERO WIDTH SPACE"], [8, "U+3164", "HANGUL FILLER"],
                  [10, "U+FEFF", "ZERO WIDTH NO-BREAK SPACE"]], EspacoInvisivel.detectar(t)
    assert_equal "Oi[U+200B]mundo[U+3164]![U+FEFF]", EspacoInvisivel.revelar(t)
    assert_equal "Oimundo !", EspacoInvisivel.remover(t)
    assert_equal "Oimundo!", EspacoInvisivel.remover(t, manter_espacos: false)
  end

  def test_blank
    assert EspacoInvisivel.em_branco?("\u3164\u200B ")
    refute EspacoInvisivel.blank?("a\u3164")
  end

  def test_cli
    exe = File.expand_path("../exe/espaco-invisivel", __dir__)
    lib = File.expand_path("../lib", __dir__)
    out, st = Open3.capture2("ruby", "-I", lib, exe, "revelar", "a\u200Bb")
    assert st.success?
    assert_equal "a[U+200B]b", out.strip
    out, = Open3.capture2("ruby", "-I", lib, exe, "detectar", stdin_data: "x\u3164")
    assert_match "U+3164", out
  end
end
