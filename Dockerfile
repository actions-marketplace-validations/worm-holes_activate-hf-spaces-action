FROM python:3.12-slim

COPY requirements.txt /requirements.txt
RUN pip install --no-cache-dir -r /requirements.txt

COPY entrypoint.sh /entrypoint.sh
COPY activate.py /activate.py

RUN chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]
