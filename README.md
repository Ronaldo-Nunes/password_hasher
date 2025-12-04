# passhash

CLI simples para gerar hashes de senha usando bcrypt (prefixo `$2b$`).

- Rounds (custo): configurável de 4 a 31 (padrão 10)
- Entrada segura: leitura via prompt oculto (`getpass`), `--stdin` ou `--password`
- Saída: hash ASCII pronto para uso em seeds/script SQL

## Instalação (Poetry)

```powershell
# dentro da pasta do projeto
poetry install
poetry run passhash --help
```

Para uso global (recomendado para utilitário de linha de comando):

```powershell
# se tiver pipx
pipx install .
# então
passhash --help
```

Ou com Poetry somente no projeto:

```powershell
poetry run passhash -r 10
```

## Uso

```powershell
# prompt seguro
passhash -r 10
# ou via Poetry
poetry run passhash -r 10

# ler via stdin (útil para automação)
"minha-senha" | passhash -r 12 --stdin

# cuidado: passar senha por argumento pode vazar em histórico/process list
passhash -r 12 -p "minha-senha"
```

## Notas importantes
- Limite do bcrypt: até 72 bytes em UTF-8 (não caracteres). Se a senha exceder, o comando falha com erro claro.
- Prefixo: usa `$2b$` (atual e amplamente compatível). Não há suporte especial para `$2y$` (PHP legado).
- Compatibilidade: o hash gerado funciona em diversos sistemas e linguagens que aceitam bcrypt `$2b$`.

## Testes

```powershell
poetry run pytest -q
```