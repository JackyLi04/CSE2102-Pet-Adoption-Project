"""Tests API calls of admin routes"""
import pytest
from flask import json
from app import app
import sqlite3

def test_get_logs():
    '''Tests the get_logs api call'''

    client = app.test_client()

    response = client.get('/api/admin/read_logs', query_string={})
    assert response.status_code == 200
    assert len(response.json) > 0
    assert response.json[0]['error_id'] == 0


if __name__ == '__main__':
    pytest.main()