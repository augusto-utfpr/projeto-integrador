FROM python:3.12 AS construcao
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/instalado -r requirements.txt

FROM python:3.12-slim
WORKDIR /app
COPY --from=construcao /instalado /usr/local
COPY src/ ./src/
COPY api/ ./api/
# O verificador viaja na imagem porque, no perfil completo, ele PRECISA rodar
# de dentro da rede: banco, objetos e modelo não publicam porta e só existem
# pelos nomes de serviço. Ver infra/README.md.
COPY scripts/ ./scripts/
ENV PYTHONPATH=/app/src \
    PYTHONUNBUFFERED=1
EXPOSE 8000
CMD ["uvicorn", "api.principal:app", "--host", "0.0.0.0", "--port", "8000"]
