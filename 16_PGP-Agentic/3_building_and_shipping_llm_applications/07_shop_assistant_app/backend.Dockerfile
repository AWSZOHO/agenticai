# The backend image: Python + our packages + our code
FROM python:3.12-slim
WORKDIR /app

# Packages first: if only the code changes, Docker reuses this step from its cache
COPY requirements-backend.txt .
RUN pip install --no-cache-dir -r requirements-backend.txt

# Download the free embedding model into the image, so the container starts without fetching it
ENV FASTEMBED_CACHE_PATH=/app/models
RUN python -c "from fastembed import TextEmbedding; TextEmbedding('sentence-transformers/all-MiniLM-L6-v2', cache_dir='/app/models')"

COPY shop_rag.py backend.py shop_policies.txt ./
EXPOSE 8000
CMD ["uvicorn", "backend:app", "--host", "0.0.0.0", "--port", "8000"]
