FROM python:3.12

COPY . /codenames/backend/
WORKDIR /codenames/backend

RUN python3 -m venv .venv
RUN pip install -r requirements.txt

EXPOSE 8000

CMD fastapi run main.py