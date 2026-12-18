# LocaliX — YML Translator

Tradutor automático de arquivos de localização `.yml` de jogos e mods da Paradox para português brasileiro (PT-BR), pensado para jogadores comuns: selecionar uma pasta, traduzir e jogar.

> **Estado atual:** projeto arquivado para retomada futura. Este repositório guarda a especificação, o histórico, o roteiro de continuação e o **código-fonte original** do LocaliX, criado por Mikhail Monteiro em janeiro de 2026 e recuperado em 18/12/2026 do pacote `TRADUÇÕES.rar` enviado pelo autor em 03/02/2026. No código original a tradução ainda é simulada (placeholder): a interface, o backup automático e o log funcionam, mas o motor de tradução real não foi implementado, e não há registro de teste final concluído. Ver [docs/HISTORICO.md](docs/HISTORICO.md).

## Estrutura

- `src/Localix.py` — código-fonte original (27/01/2026), interface Tkinter com 5 abas
- `LocaliX.spec` e `LocaliX_debug.spec` — arquivos de empacotamento do PyInstaller da época
- `docs/ESPECIFICACAO.md` — especificação original completa
- `docs/HISTORICO.md` — linha do tempo reconstruída do projeto
- `ROADMAP.md` — próximos passos para retomar

## Objetivo

Permitir que qualquer jogador traduza automaticamente os arquivos `.yml` de localização de um jogo ou mod Paradox para PT-BR, substituindo os arquivos originais na mesma pasta, com segurança (backup automático e restauração em caso de erro).

## Jogos compatíveis (especificação original)

- Europa Universalis IV
- Crusader Kings II e III
- Victoria II e III
- Hearts of Iron IV
- Stellaris
- Futuros jogos Paradox que usem localização em `.yml`

## Fluxo de uso planejado

1. O usuário seleciona uma única pasta (do jogo ou do mod).
2. Todos os arquivos `.yml` são analisados.
3. Apenas os textos visíveis ao jogador são traduzidos, preservando chaves, estruturas e variáveis.
4. Antes de substituir, o programa faz backup automático dos originais.
5. Em caso de erro, restaura os originais e remove o backup temporário.
6. Em caso de sucesso, mantém o backup com restauração manual disponível.

## Tecnologia (especificação original)

- Python com interface gráfica (GUI)
- Motor de tradução: Google Translator via biblioteca `deep-translator`, em blocos de 50 textos
- Empacotamento para Windows com PyInstaller (executável `LocaliX / YML Translator`, versão 1.0.0)
- Requer internet para traduzir

Detalhes completos em [docs/ESPECIFICACAO.md](docs/ESPECIFICACAO.md). Próximos passos em [ROADMAP.md](ROADMAP.md).

## Autoria

© 2026 Mikhail Monteiro. Projeto pessoal, publicado para preservação e eventual continuação.
