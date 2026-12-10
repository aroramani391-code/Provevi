# Illustrative CUDA 12.1 + Python 3.11 image for ProvEvi.
# Ghidra and Radare2 are NOT bundled here; mount them from the host or install
# via the entrypoint when licence terms allow.

FROM nvcr.io/nvidia/cuda:12.1.1-cudnn8-runtime-ubuntu22.04

ENV DEBIAN_FRONTEND=noninteractive \
    LANG=C.UTF-8 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

RUN apt-get update \
 && apt-get install -y --no-install-recommends \
      python3.11 python3.11-venv python3-pip \
      build-essential git curl ca-certificates \
      graphviz \
 && rm -rf /var/lib/apt/lists/*

RUN update-alternatives --install /usr/bin/python python /usr/bin/python3.11 10

WORKDIR /workspace/provevi

COPY requirements/base.txt         requirements/base.txt
COPY requirements/train-cu121.txt  requirements/train-cu121.txt
COPY requirements/analysis-tools.txt requirements/analysis-tools.txt

RUN python -m pip install --upgrade pip \
 && python -m pip install -r requirements/base.txt \
 && python -m pip install --extra-index-url https://download.pytorch.org/whl/cu121 \
       -r requirements/train-cu121.txt \
 && python -m pip install -r requirements/analysis-tools.txt

COPY . .

RUN python -m pip install -e .

CMD ["python", "-m", "provevi.cli", "doctor"]
