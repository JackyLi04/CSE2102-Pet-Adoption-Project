"""Tests API calls of admin routes"""
import pytest
from flask import json
from app import app
import sqlite3

def test_get_logs():
    '''Tests the get_logs api call
    
    creates an error log entry, checks if there, then deletes it
    '''
    client = app.test_client()
    #CREATE ERROR LOG ENTRY
    response = client.post('/api/db_query', json={
        'action': 'create',
        'table': 'error_logs',
        'error_id': 1,
        'timestamp': '2024',
        'error_message': 'test',
        'severity_level': 999,
        'user_id': 999
    })
    before_delete = len(response.json)

    response = client.get('/api/admin/read_logs', query_string={})
    assert response.status_code == 200
    assert len(response.json) > 0
    assert response.json[0]['error_id'] == 1

    #DELETE ERROR LOG ENTRY
    response = client.post('/api/db_query', json={
        'action': 'delete',
        'table': 'error_logs',
        'error_id': 1
    })

    response = client.get('/api/admin/read_logs', query_string={})
    after_delete = len(response.json)

    assert response.status_code == 200
    assert after_delete == (before_delete - 1)

def test_get_applications():
    '''Tests getting the applications. Will create a form for test purposes'''

    client = app.test_client()

    #CREATE APPLICATION ENTRY
    client.post('/api/db_query', json={
        'action': 'create',
        'table': 'applications',
        'user_id': 999,
        'questionnaire': 'q1:aq2:a',
        'status': 'pending',
        'last_updated': '2024',
        'comments': 'tbd'
    })

    response = client.get('/api/admin/applications/read_form', query_string={})
    assert response.status_code == 200
    assert len(response.json) > 0
    assert response.json[0]['application_id'] == 1

def test_update_applications():

    client = app.test_client()

    #UPDATE THE ENTRY
    response = client.post('/api/admin/applications/update_form', json={
        'action':'update',
        'table':'applications',
        'application_id': 1,
        'status': 'approved'
    })
    assert response.status_code == 200
    assert response.json['message'] == 'success | updated entry in applications'

    #CHECK THE ENTRY YOU UPDATED
    response = client.get('/api/admin/applications/read_form', query_string={})
    assert response.json[0]['status'] == 'approved'

def test_del_application():

    client = app.test_client()

    response = client.post('/api/admin/applications/delete_form', )
if __name__ == '__main__':
    pytest.main()