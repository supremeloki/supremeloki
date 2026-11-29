# Runs the same suite as CI, without touching the live profile.
FROM python:3.12-slim

WORKDIR /app
COPY . .
RUN python -m pip install --no-cache-dir -e . pytest

CMD ["python", "-m", "pytest", "-q"]
