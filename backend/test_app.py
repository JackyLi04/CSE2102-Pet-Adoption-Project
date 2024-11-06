"""Tests API calls of admin routes"""
import pytest
from flask import json
from app import app
import sqlite3

#connect database
connection = sqlite3.connect('app_database.db')
cursor = connection.cursor()


if __name__ == '__main__':
    pytest.main()