def test_create_and_get_session(client):
    payload = {'game_name': 'Demo', 'scene': 'Level1', 'duration_s': 62.5, 'avg_fps': 58.0, 'min_fps': 12.0,
               'logs': [{'level': 'Error', 'message': 'NullReference', 't': 12.3}]}
    r = client.post('/sessions', json=payload)
    assert r.status_code == 201
    detail = client.get(f'/sessions/{r.json()["id"]}').json()
    assert detail['scene'] == 'Level1'
    assert len(detail['logs']) == 1

def test_unknown_session_returns_404(client):
    assert client.get('/sessions/999').status_code == 404