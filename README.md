# Doc Parser API

API desenvolvida em Python com FastAPI para extração de texto de imagens utilizando OCR (Tesseract).

## Funcionalidades

- Upload de arquivos de imagem
- Extração de texto automática com OCR
- API REST documentada com Swagger

## Tecnologias

- Python
- FastAPI
- Tesseract OCR
- Pillow

## Endpoints

### GET /
Status da API.

### GET /health
Verificação de saúde da API.

### POST /extract
Recebe uma imagem e retorna o texto extraído.

## Como rodar

```bash
uvicorn main:app --reload
```

Acesse:

```text
http://127.0.0.1:8000/docs
```

## Exemplo de uso

Envie uma imagem com texto no endpoint `/extract` e receba o conteúdo extraído em JSON.

## Objetivo

Projeto desenvolvido para estudo, portfólio e demonstração prática de Python Backend com OCR.
