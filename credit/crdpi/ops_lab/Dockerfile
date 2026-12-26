FROM python:3.12-slim
WORKDIR /lab
RUN apt-get update && apt-get install -y --no-install-recommends libgomp1 && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd -m demo && mkdir -p /store /lab/mlruns && chown demo /store /lab/mlruns
COPY lab.py .
USER demo
ENV LAB_STORE=/store
CMD ["uvicorn","lab:app","--host","0.0.0.0","--port","8000"]
