# Python base
FROM python:3.10-slim

# Set the working directory
WORKDIR /app

COPY ./requirements.txt requirements.txt

RUN pip3 install --no-cache-dir -r requirements.txt

RUN rm requirements.txt
