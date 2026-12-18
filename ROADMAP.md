# Roteiro de continuação

Para quando o projeto for retomado. Ordem sugerida, do essencial ao polimento:

## 1. Recuperar ou reconstruir a base

- [ ] Procurar o código original no PC do autor (`main.py`, script consolidado, `.bat`, `.ico`) e versionar aqui
- [ ] Se não existir mais, reconstruir a partir de [docs/ESPECIFICACAO.md](docs/ESPECIFICACAO.md)

## 2. Motor de tradução real

- [ ] Parser de `.yml` da Paradox preservando chaves, variáveis, cores e estrutura
- [ ] Tradução de verdade (sem placeholder): avaliar `deep-translator` (Google) e alternativas gratuitas com cota (Gemini API, Groq) ou modelo local
- [ ] Blocos de 50 textos, cache de repetidos, detecção de PT-BR, preservação de termos-chave
- [ ] Backup automático + restauração em erro e restauração manual
- [ ] Log detalhado em `.txt`

## 3. Interface

- [ ] Abas Principal, Detalhes, Personalização, Ajuda e compatibilidade, Sobre
- [ ] Temas (Padrão do Windows, Claro, Escuro, temáticos) e escala 50%–200%
- [ ] Ícone pin de localização com X; logo dentro da aplicação
- [ ] Barra de progresso e popups de início, sucesso e erro

## 4. Teste real

- [ ] Testar num mod de verdade (ex.: Morgenröte, Victoria 3) com pasta copiada, nunca direto no original
- [ ] Conferir no jogo: textos traduzidos, variáveis intactas, sem quebrar o carregamento
- [ ] Testar restauração do backup

## 5. Empacotamento e publicação

- [ ] PyInstaller gerando `LocaliX / YML Translator` 1.0.0
- [ ] Zip de distribuição com hash `.sha256`
- [ ] Release neste repositório com notas de versão
