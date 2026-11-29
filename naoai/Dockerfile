# Image NAOAI = image NAOTA goc dung commit do + doi ten (naoai/doi_ten.py).
# Khong build lai tu dau: lay nguyen image goc da build san, chi doi chu hien thi va duong cap nhat.
ARG GOC_SHA
FROM ghcr.io/vuongtex/naota:${GOC_SHA}
USER root
COPY doi_ten.py /tmp/doi_ten.py
COPY logo /tmp/logo
RUN python /tmp/doi_ten.py /app && rm -rf /tmp/doi_ten.py /tmp/logo \
    && cd /app && python -m compileall -q server
ENV NAOTA_IMAGE_SOURCE=ghcr.io/maivannhan2025-bot/naoai
LABEL org.opencontainers.image.source="https://github.com/maivannhan2025-bot/naoai" \
      org.opencontainers.image.title="NAOAI" \
      org.opencontainers.image.description="NAOAI - Mai Van Nhan (maivannhan.com)"
USER naota
