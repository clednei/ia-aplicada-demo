# IA Aplicada Demo — Assistente com base de conhecimento

[![Testes](https://github.com/clednei/ia-aplicada-demo/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/clednei/ia-aplicada-demo/actions/workflows/tests.yml)

Exemplo didático de integração de um LLM local com recuperação lexical de documentos (uma abordagem simples de RAG). Python 3.10+, sem dependências adicionais. Projeto de estudo com apoio de IA; não é o código do Neo.

## Executar

Instale o Ollama em seu ambiente e baixe um modelo compatível de sua preferência. Com o serviço local ativo:

```bash
python assistente.py --model llama3.2 "Qual é o prazo de suporte?"
```

A base em knowledge/ contém regras fictícias. O programa seleciona trechos por palavras, envia apenas os trechos relevantes ao modelo local e exige referências numeradas válidas. Se não houver correspondência, responde que não encontrou evidência sem acionar o modelo.

```bash
python -m unittest discover -s tests -v
```

Os testes usam um cliente simulado, não exigem Ollama nem internet. A correspondência lexical e a checagem de referências não garantem a veracidade da resposta. Revise saídas e não utilize dados pessoais ou credenciais.
