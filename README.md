# Removedor de Fundo com FastAPI

Este projeto é uma **API em Python** que remove o fundo de imagens utilizando a biblioteca **rembg**.
A API recebe uma imagem e retorna a mesma imagem com o fundo removido.

---

# Tecnologias utilizadas

* Python
* FastAPI
* rembg
* NumPy
* Pillow

---

# 1. Pré-requisitos

Antes de começar, você precisa ter instalado:

* **Python 3.10 ou superior**
* **pip** (gerenciador de pacotes do Python)
* **Git**

Verifique se já possui instalados:

```bash
python3 --version
pip --version
git --version
```

---

# 2. Clonar o projeto

Clone o repositório do GitHub:

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
```

Entre na pasta do projeto:

```bash
cd removedor-de-fundo
```

---

# 3. Criar o ambiente virtual

É recomendado utilizar um **ambiente virtual** para evitar conflitos entre dependências.

Crie o ambiente virtual:

```bash
python3 -m venv venv
```

Isso criará uma pasta chamada:

```
venv/
```

---

# 4. Ativar o ambiente virtual

### Linux / Mac

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

Após ativar, o terminal ficará parecido com:

```
(venv) usuario@pc:~/removedor-de-fundo$
```

---

# 5. Atualizar o pip (opcional, mas recomendado)

```bash
pip install --upgrade pip
```

---

# 6. Instalar as dependências do projeto

Com o ambiente virtual ativo, instale as dependências:

```bash
pip install -r requirements.txt
```

O arquivo **requirements.txt** contém:

```
rembg
numpy==1.26.4
pillow
fastapi[standard]
```

---

# 7. Estrutura do projeto

A estrutura básica do projeto é:

```
removedor-de-fundo
│
├── main.py
├── requirements.txt
├── README.md
└── venv/
```

---

# 8. Rodar a API

Execute o servidor com:

```bash
fastapi dev main.py
```

ou utilizando **uvicorn**:

```bash
uvicorn main:app --reload
```

O servidor iniciará em:

```
http://127.0.0.1:8000
```

---

# 9. Acessar a documentação automática

O FastAPI gera automaticamente uma interface de testes.

Abra no navegador:

```
http://127.0.0.1:8000/docs
```

Nessa página você poderá:

* enviar imagens
* testar os endpoints
* visualizar as respostas da API

---

# 10. Endpoint disponível

## Upload de imagem

```
POST /upload-image
```

Este endpoint recebe uma imagem e retorna a imagem com o fundo removido.

### Formatos suportados

* PNG
* JPG
* JPEG
* WEBP

---

# 11. Exemplo de requisição com curl

Você pode testar a API pelo terminal:

```bash
curl -X POST "http://127.0.0.1:8000/upload-image" \
  -H "accept: image/png" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@imagem.jpg" \
  --output resultado.png
```

A imagem **resultado.png** será salva com o fundo removido.

---

# 12. Exemplo de requisição com Python

```python
import requests

url = "http://127.0.0.1:8000/upload-image"

files = {
    "file": open("imagem.jpg", "rb")
}

response = requests.post(url, files=files)

with open("resultado.png", "wb") as f:
    f.write(response.content)
```

---

# 13. Desativar o ambiente virtual

Quando terminar de usar o projeto:

```bash
deactivate
```

---

# Autor

Projeto desenvolvido para fins de estudo e prática com **Python, FastAPI e processamento de imagens**.
