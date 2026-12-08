# frozen_string_literal: true

require_relative "espaco_invisivel/version"

# Gere, detecte, revele e remova caracteres invisíveis Unicode.
# Generate, detect, reveal and strip invisible Unicode characters.
module EspacoInvisivel
  class Error < ArgumentError; end

  InvisibleChar = Struct.new(:id, :codepoint, :name, :note) do
    def char = [codepoint].pack("U")
    def label = format("U+%04X", codepoint)
  end

  TYPES = [
    InvisibleChar.new("hangul", 0x3164, "HANGUL FILLER", "Mais compatível: nicks de Free Fire, Instagram, WhatsApp"),
    InvisibleChar.new("zwsp", 0x200B, "ZERO WIDTH SPACE", "Espaço de largura zero"),
    InvisibleChar.new("zwnj", 0x200C, "ZERO WIDTH NON-JOINER", "Não-juntor de largura zero"),
    InvisibleChar.new("zwj", 0x200D, "ZERO WIDTH JOINER", "Juntor de largura zero (emojis)"),
    InvisibleChar.new("wj", 0x2060, "WORD JOINER", "Impede quebra de linha, sem largura"),
    InvisibleChar.new("braille", 0x2800, "BRAILLE PATTERN BLANK", "Parece um espaço comum"),
    InvisibleChar.new("ideografico", 0x3000, "IDEOGRAPHIC SPACE", "Espaço largo (CJK)"),
    InvisibleChar.new("hangul-meia", 0xFFA0, "HALFWIDTH HANGUL FILLER", "Hangul Filler estreito")
  ].to_h { |c| [c.id, c] }.freeze

  EXTRA = {
    0x00A0 => "NO-BREAK SPACE", 0x00AD => "SOFT HYPHEN", 0x034F => "COMBINING GRAPHEME JOINER",
    0x061C => "ARABIC LETTER MARK", 0x115F => "HANGUL CHOSEONG FILLER", 0x1160 => "HANGUL JUNGSEONG FILLER",
    0x180E => "MONGOLIAN VOWEL SEPARATOR", 0x200E => "LEFT-TO-RIGHT MARK", 0x200F => "RIGHT-TO-LEFT MARK",
    0x202A => "LEFT-TO-RIGHT EMBEDDING", 0x202B => "RIGHT-TO-LEFT EMBEDDING", 0x202C => "POP DIRECTIONAL FORMATTING",
    0x202D => "LEFT-TO-RIGHT OVERRIDE", 0x202E => "RIGHT-TO-LEFT OVERRIDE", 0x202F => "NARROW NO-BREAK SPACE",
    0x205F => "MEDIUM MATHEMATICAL SPACE", 0x2061 => "FUNCTION APPLICATION", 0x2062 => "INVISIBLE TIMES",
    0x2063 => "INVISIBLE SEPARATOR", 0x2064 => "INVISIBLE PLUS", 0x2066 => "LEFT-TO-RIGHT ISOLATE",
    0x2067 => "RIGHT-TO-LEFT ISOLATE", 0x2068 => "FIRST STRONG ISOLATE", 0x2069 => "POP DIRECTIONAL ISOLATE",
    0xFEFF => "ZERO WIDTH NO-BREAK SPACE"
  }.merge((0x2000..0x200A).to_h { |cp| [cp, "EN/EM SPACE FAMILY"] }).freeze

  ALL_INVISIBLE = TYPES.values.to_h { |c| [c.codepoint, c.name] }.merge(EXTRA).freeze
  SPACEY = ([0x00A0, 0x2800, 0x3000, 0x3164, 0xFFA0, 0x202F, 0x205F] + (0x2000..0x200A).to_a).freeze

  module_function

  # Retorna +count+ caracteres invisíveis de um tipo (veja TYPES).
  def gerar(count = 1, tipo = "hangul")
    raise Error, "tipo desconhecido: #{tipo}; use #{TYPES.keys.join(', ')}" unless TYPES.key?(tipo)
    raise Error, "count deve ser um inteiro entre 1 e 10000" unless count.is_a?(Integer) && count.between?(1, 10_000)

    TYPES[tipo].char * count
  end

  # Lista os invisíveis como [indice, "U+XXXX", nome].
  def detectar(texto)
    texto.each_char.with_index.filter_map do |ch, i|
      cp = ch.ord
      [i, format("U+%04X", cp), ALL_INVISIBLE[cp]] if ALL_INVISIBLE.key?(cp)
    end
  end

  # Troca cada invisível por um marcador visível como [U+3164].
  def revelar(texto)
    texto.each_char.map { |ch| ALL_INVISIBLE.key?(ch.ord) ? format("[U+%04X]", ch.ord) : ch }.join
  end

  # Remove os invisíveis; espaços em branco viram espaço comum se manter_espacos.
  def remover(texto, manter_espacos: true)
    texto.each_char.filter_map do |ch|
      cp = ch.ord
      next ch unless ALL_INVISIBLE.key?(cp)

      " " if manter_espacos && SPACEY.include?(cp)
    end.join
  end

  # true se o texto só parece vazio.
  def em_branco?(texto)
    texto.each_char.all? { |ch| ch.match?(/\s/) || ALL_INVISIBLE.key?(ch.ord) }
  end

  class << self
    alias_method :generate, :gerar
    alias_method :find, :detectar
    alias_method :reveal, :revelar
    alias_method :strip, :remover
    alias_method :blank?, :em_branco?
  end
end
