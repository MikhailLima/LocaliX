# Especificação original do LocaliX

Reconstruída em 18/12/2026 a partir do histórico de conversas do autor com o ChatGPT (janeiro de 2026), incluindo o "resumão oficial" do projeto colado pelo autor em 27/01/2026.

## Nome e identidade

- Nome: **LocaliX**, subtítulo **YML Translator**
- Executável: `LocaliX / YML Translator`, versão 1.0.0
- Tela Sobre: "© 2026 Mikhail Monteiro"
- Ícone: pin de localização com um X, sem texto; logo completo apenas dentro da aplicação
- Logo: "LocaliX / YML Translator" em fonte sans-serif, fundo transparente

## Objetivo

Traduzir automaticamente arquivos `.yml` de localização de jogos/mods Paradox para PT-BR, substituindo os originais na mesma pasta, com segurança.

## Jogos citados como compatíveis

Europa Universalis IV, Crusader Kings II e III, Victoria II e III, Hearts of Iron IV, Stellaris e futuros jogos Paradox com `.yml`.

## Fluxo

1. Selecionar uma única pasta (jogo ou mod).
2. Analisar todos os `.yml`.
3. Traduzir só textos visíveis ao jogador, preservando chaves, estruturas e variáveis.
4. Backup automático antes de substituir.
5. Em erro: restaurar originais e remover backup temporário.
6. Em sucesso: manter backup com restauração manual disponível.

## Motor de tradução

- Google Translator via biblioteca `deep-translator`
- Tradução em blocos de 50 textos, com barra de progresso por blocos
- Detecção de texto já em PT-BR (ignorar)
- Cache/reaproveitamento de textos repetidos
- Preservação de termos-chave
- Limite de caracteres por texto (0–5000)
- Log detalhado em `.txt`: traduzidos, ignorados, reaproveitados, nº de arquivos, tamanhos, caminho do log e do backup
- Popups antes da tradução, de sucesso e de erro

## Interface

- Abas: Principal, Detalhes, Personalização, Ajuda e compatibilidade, Sobre
- Temas: Padrão do Windows, Claro, Escuro e temáticos (ex.: Victoria, EUA, Crusader Kings)
- Escala de interface de 50% a 200% em tempo real

## Tecnologia e empacotamento

- Python com GUI
- PyInstaller para gerar o `.exe` Windows (Python embutido)
- Requer internet para traduzir
- Alerta: antivírus pode estranhar executável não assinado

## Arquivos citados na época

Código Python consolidado (`main.py` e script único), arquivos `.bat` de build, ícone `.ico`, log `.txt`, backups dos `.yml`. Não há registro de zip de distribuição nem instalador.
