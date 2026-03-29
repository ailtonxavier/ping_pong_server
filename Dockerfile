# Usa uma imagem oficial do Python, versão slim
FROM python:3.11-slim

# Define o diretório de trabalho
WORKDIR /app

# 1. Copia PRIMEIRO o requirements.txt
COPY requirements.txt .

# 2. Instala as dependências (o --no-cache-dir ajuda a manter a imagem leve)
RUN pip install --no-cache-dir -r requirements.txt

# 3. Depois copia o código do servidor
COPY server.py .

# Expõe a porta UDP
EXPOSE 5005/udp

# Comando para iniciar
CMD ["python", "-u", "server.py"]
