FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install -r flask_api/requirements.txt

CMD ["streamlit","run","streamlit_app/app.py","--server.port=8501","--server.address=0.0.0.0"]