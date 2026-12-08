FROM python:3.11-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1 HF_HOME=/app/cache
RUN useradd -m -u 1000 demo && chown demo /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
USER demo
COPY --chown=demo . .
RUN python -c "from coverage_model import load_encoder; load_encoder()"
EXPOSE 7860
CMD ["gunicorn","--bind","0.0.0.0:7860","--workers","1","--timeout","180","server:app"]
