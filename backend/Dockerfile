FROM python:3.9

WORKDIR /app

#requirements download
COPY requirements.txt .
RUN pip3 install -r requirements.txt

#entire backend directory
COPY . .

#init databse
RUN python -c "from db_init import initialize_database; initialize_database()"

#start Flask app
CMD [ "python3", "app.py" ]