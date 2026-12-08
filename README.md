# espaco-invisivel

Gere **espaço invisível** para copiar e colar (nick invisível no Free Fire, nome em branco no WhatsApp, quebra de linha na bio do Instagram) e encontre caracteres invisíveis escondidos em textos. Biblioteca Python + CLI, sem dependências.

Quer copiar com um toque e testar no navegador? Use o gerador de [Espaço Invisível](https://fontedeletra.com/espaco-invisivel/).

## Recursos

- Gera 8 tipos: Hangul Filler (U+3164, o mais compatível), largura zero (U+200B), ZWNJ, ZWJ, Word Joiner, braille vazio (U+2800), espaço ideográfico e Hangul Filler estreito
- Detecta mais de 40 caracteres invisíveis ou "em branco" (marcas de direção, BOM, espaços especiais)
- Revela os invisíveis como `[U+200B]` e remove tudo para limpar textos copiados
- `is_blank()` diz se um nome só parece vazio
- Funções em português e inglês, tipagem incluída, Python 3.8+

## Instalação

```bash
pip install espaco-invisivel
```

## Uso (Python)

```python
import espaco_invisivel as ei

ei.gerar(5)                  # 5 × U+3164 (Hangul Filler)
ei.gerar(3, "braille")       # 3 × U+2800
ei.detectar("Oi\u200bmundo") # [(2, 'U+200B', 'ZERO WIDTH SPACE')]
ei.revelar("Oi\u200bmundo")  # 'Oi[U+200B]mundo'
ei.remover("Oi\u200bmundo")  # 'Oimundo'
ei.esta_em_branco("\u3164")  # True
```

Nomes em inglês: `generate`, `find`, `reveal`, `strip`, `is_blank`. Os tipos ficam em `ei.TYPES`.

## Uso (CLI)

```bash
espaco-invisivel gerar 10                 # 10 Hangul Filler
espaco-invisivel gerar 3 -t zwsp -n       # sem quebra de linha no final
espaco-invisivel gerar 1 | xclip -sel c   # direto para a área de transferência (Linux)
espaco-invisivel detectar "texto copiado"
cat bio.txt | espaco-invisivel revelar
espaco-invisivel remover $'nome\u3164'
espaco-invisivel tipos
```

## Tipos do gerador

| tipo | código | uso |
| --- | --- | --- |
| hangul | U+3164 | nick invisível no Free Fire, Instagram, WhatsApp |
| zwsp | U+200B | separador invisível sem largura |
| zwnj | U+200C | não-juntor de largura zero |
| zwj | U+200D | juntor de largura zero |
| wj | U+2060 | impede quebra de linha |
| braille | U+2800 | parece um espaço comum |
| ideografico | U+3000 | espaço largo |
| hangul-meia | U+FFA0 | Hangul Filler estreito |

## Observações

- Cada app filtra caracteres de um jeito. Teste antes de salvar: se um tipo for removido, tente outro.
- Caracteres invisíveis em nomes podem confundir leitores de tela.
- Guia completo e lista de todos os caracteres: [Espaco Invisivel](https://fontedeletra.com/espaco-invisivel/).

## English

Generate, detect, reveal and strip invisible Unicode characters (Hangul Filler, zero-width space, braille blank and 40+ others). Zero dependencies.

## Licença

MIT © Fonte de Letra
