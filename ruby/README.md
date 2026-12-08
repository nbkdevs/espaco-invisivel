# espaco-invisivel (Ruby)

Gem Ruby para gerar espaço invisível (Hangul Filler U+3164, largura zero U+200B, braille vazio U+2800...) e para detectar, revelar e remover caracteres invisíveis escondidos em textos. Sem dependências.

Lista completa dos caracteres e teste no navegador: [Espaco Invisivel](https://fontedeletra.com/espaco-invisivel/).

## Instalação

```bash
gem install espaco-invisivel
```

## Uso

```ruby
require "espaco_invisivel"

EspacoInvisivel.gerar(5)               # 5 × U+3164
EspacoInvisivel.gerar(3, "braille")    # 3 × U+2800
EspacoInvisivel.detectar("Oi\u200Bmundo") # [[2, "U+200B", "ZERO WIDTH SPACE"]]
EspacoInvisivel.revelar("Oi\u200Bmundo")  # "Oi[U+200B]mundo"
EspacoInvisivel.remover("Oi\u200Bmundo")  # "Oimundo"
EspacoInvisivel.em_branco?("\u3164")      # true
```

Aliases em inglês: `generate`, `find`, `reveal`, `strip`, `blank?`.

## CLI

```bash
espaco-invisivel gerar 10
espaco-invisivel gerar 3 zwsp
espaco-invisivel detectar "texto copiado"
cat bio.txt | espaco-invisivel revelar
espaco-invisivel tipos
```

Tipos: `hangul`, `zwsp`, `zwnj`, `zwj`, `wj`, `braille`, `ideografico`, `hangul-meia`.

Cada app filtra caracteres de um jeito: teste antes de salvar o nome.

## Licença

MIT © Fonte de Letra
