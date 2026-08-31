"""
Unit and integration test suite for Espressume web application.
"""
import pytest
from app import app, db, Mentor, Booking, WaitlistLead

@pytest.fixture
def client():
    app.config['TESTING'] = True
    
    with app.app_context():
        from app import init_db
        init_db()

        with app.test_client() as client:
            yield client


def test_landing_page(client):
    """Test landing page loads with chalkboard header and menu board layout."""
    response = client.get('/')
    assert response.status_code == 200
    assert b"Espressume" in response.data
    assert b"What's on the menu?" in response.data
    assert b"Pull up a chair" in response.data
    assert b"Rohan Mehta" in response.data
    assert b"Table 01" in response.data
    assert b"Jason Zhang" in response.data


def test_mentors_directory(client):
    """Test mentor directory with major and curated tag filters."""
    response = client.get('/mentors', follow_redirects=True)
    assert response.status_code == 200
    assert b"What's on the menu?" in response.data
    assert b"Rohan Mehta" in response.data

    # Major filter match
    resp_major = client.get('/?major=Computer+Science')
    assert resp_major.status_code == 200
    assert b"Rohan Mehta" in resp_major.data
    assert b"Jason Zhang" in resp_major.data

    # Roast filter match
    resp_roast = client.get('/?roast=Dark')
    assert resp_roast.status_code == 200
    assert b"Rohan Mehta" in resp_roast.data

    # Tag filter match
    resp_tag = client.get('/?tag=FAANG')
    assert resp_tag.status_code == 200
    assert b"Rohan Mehta" in resp_tag.data

    # Mismatch
    resp_nomatch = client.get('/?major=NonexistentDepartment999')
    assert resp_nomatch.status_code == 200
    assert b"The caf\xc3\xa9's quiet right now." in response.data or b"The caf" in resp_nomatch.data


def test_mentor_detail_page(client):
    """Test mentor detail route."""
    response = client.get('/mentors/1')
    assert response.status_code == 200
    assert b"Rohan Mehta" in response.data
    assert b"Table 01" in response.data
    assert b"Pull up a chair" in response.data


def test_booking_intent_flow(client):
    """Test GET and POST on /book/<id>."""
    # GET form
    resp_get = client.get('/book/1')
    assert resp_get.status_code == 200
    assert b"Table 01" in resp_get.data

    # POST booking
    resp_post = client.post('/book/1', data={
        'freshman_name': 'New Student',
        'freshman_email': 'newstudent@illinois.edu',
        'freshman_major': 'Freshman ECE',
        'questions_topics': 'Course roadmap advice'
    }, follow_redirects=True)
    
    assert resp_post.status_code == 200
    assert b"Spot reserved with Rohan Mehta" in resp_post.data

    # Verify saved in DB
    with app.app_context():
        new_booking = Booking.query.filter_by(freshman_email='newstudent@illinois.edu').first()
        assert new_booking is not None
        assert new_booking.mentor_id == 1


def test_my_sessions_flow(client):
    """Test freshman sessions lookup and Your Tab punch card view."""
    # Lookup existing test booking
    response = client.post('/my-sessions', data={
        'email': 'newstudent@illinois.edu'
    })
    assert response.status_code == 200
    assert b"Your Tab" in response.data
    assert b"Punch Card" in response.data
    assert b"Rohan Mehta" in response.data
    assert b"Table 01" in response.data
    assert b"Refill" in response.data


def test_waitlist_submission(client):
    """Test waitlist lead submission."""
    test_email = 'unique_waitlist_user@illinois.edu'
    response = client.post('/waitlist', data={
        'email': test_email,
        'role': 'underclassman',
        'interests': 'Pre-med BioE'
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"on the list" in response.data

    with app.app_context():
        lead = WaitlistLead.query.filter_by(email=test_email).first()
        assert lead is not None
        assert lead.role == 'underclassman'


def test_api_mentors(client):
    """Test /api/mentors JSON response."""
    response = client.get('/api/mentors')
    assert response.status_code == 200
    data = response.get_json()
    assert 'mentors' in data
    assert len(data['mentors']) >= 1
    assert data['mentors'][0]['name'] == "Rohan Mehta"


def test_admin_access(client):
    """Test /admin portal responds."""
    response = client.get('/admin/')
    assert response.status_code == 200
    assert b"Espressume Admin" in response.data
