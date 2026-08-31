import os
from datetime import datetime, timezone
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_admin import Admin
from flask_admin.contrib.sqla import ModelView

def utcnow():
    return datetime.now(timezone.utc)

# -----------------------------------------------------------------------------
# Application Setup & Deterministic Absolute Database Path
# -----------------------------------------------------------------------------
basedir = os.path.abspath(os.path.dirname(__file__))
instance_dir = os.path.join(basedir, 'instance')
os.makedirs(instance_dir, exist_ok=True)
default_sqlite_path = os.path.join(instance_dir, 'illini_chats.db')

app = Flask(__name__, instance_path=instance_dir)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'espressume-dev-secret-key-2026')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', f"sqlite:///{default_sqlite_path}")
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['FLASK_ADMIN_SWATCH'] = 'cerulean'

db = SQLAlchemy(app)

# -----------------------------------------------------------------------------
# Database Models
# -----------------------------------------------------------------------------
class Mentor(db.Model):
    __tablename__ = 'mentors'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    year = db.Column(db.String(50), default="Upperclassman (Junior/Senior)")
    major = db.Column(db.String(120), nullable=False)
    company_or_lab = db.Column(db.String(150), nullable=False)
    short_bio = db.Column(db.String(255), nullable=False)
    bio = db.Column(db.Text, nullable=False)
    tags = db.Column(db.String(255), default="")  # comma-separated
    photo_url = db.Column(db.String(500), default="https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=400&h=400&fit=crop&crop=face")
    calendly_link = db.Column(db.String(500), default="https://calendly.com")
    price = db.Column(db.Integer, default=10)  # Price in USD (e.g. $10 group chat)
    session_format = db.Column(db.String(100), default="Group Chat (4-5 Students)")
    max_capacity = db.Column(db.Integer, default=5)
    active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=utcnow)

    bookings = db.relationship('Booking', backref='mentor', lazy=True, cascade="all, delete-orphan")

    @property
    def tag_list(self):
        if not self.tags:
            return []
        return [t.strip() for t in self.tags.split(',') if t.strip()]

    @property
    def roast_level(self):
        if "Senior" in self.year:
            return "Dark Roast"
        elif "Junior" in self.year:
            return "Medium Roast"
        return "House Blend"

    @property
    def table_number(self):
        return f"Table {self.id:02d}"

    def __repr__(self):
        return f"<Mentor {self.name} - {self.company_or_lab}>"


class Booking(db.Model):
    __tablename__ = 'bookings'

    id = db.Column(db.Integer, primary_key=True)
    mentor_id = db.Column(db.Integer, db.ForeignKey('mentors.id'), nullable=False)
    freshman_name = db.Column(db.String(100), nullable=False)
    freshman_email = db.Column(db.String(120), nullable=False)
    freshman_major = db.Column(db.String(120), default="Underclassman / First-Year")
    questions_topics = db.Column(db.Text, default="")
    calendly_event_id = db.Column(db.String(100), nullable=True)
    status = db.Column(db.String(50), default="Confirmed")  # Confirmed, Completed, Cancelled
    created_at = db.Column(db.DateTime, default=utcnow)

    @property
    def table_number(self):
        if self.mentor:
            return self.mentor.table_number
        return f"Table {self.mentor_id:02d}"

    def __repr__(self):
        return f"<Booking #{self.id} for {self.freshman_email} with Mentor {self.mentor_id}>"


class WaitlistLead(db.Model):
    __tablename__ = 'waitlist_leads'

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), nullable=False)
    role = db.Column(db.String(50), default="underclassman")  # underclassman, upperclassman_host
    interest_topics = db.Column(db.Text, default="")
    created_at = db.Column(db.DateTime, default=utcnow)

    def __repr__(self):
        return f"<WaitlistLead {self.email} ({self.role})>"

# -----------------------------------------------------------------------------
# Admin Views
# -----------------------------------------------------------------------------
class MentorAdmin(ModelView):
    column_list = ['id', 'name', 'year', 'major', 'company_or_lab', 'price', 'session_format', 'active']
    column_searchable_list = ['name', 'major', 'company_or_lab', 'tags', 'year']
    column_filters = ['active', 'price', 'session_format', 'year']
    form_columns = ['name', 'year', 'major', 'company_or_lab', 'short_bio', 'bio', 'tags', 'photo_url', 'calendly_link', 'price', 'session_format', 'max_capacity', 'active']


class BookingAdmin(ModelView):
    column_list = ['id', 'mentor', 'freshman_name', 'freshman_email', 'freshman_major', 'status', 'created_at']
    column_searchable_list = ['freshman_name', 'freshman_email', 'freshman_major']
    column_filters = ['status', 'mentor_id']
    form_columns = ['mentor', 'freshman_name', 'freshman_email', 'freshman_major', 'questions_topics', 'status']


class WaitlistLeadAdmin(ModelView):
    column_list = ['id', 'email', 'role', 'interest_topics', 'created_at']
    column_searchable_list = ['email', 'role']
    column_filters = ['role']


admin = Admin(app, name='Espressume Admin')
admin.add_view(MentorAdmin(Mentor, db.session, name='Mentors'))
admin.add_view(BookingAdmin(Booking, db.session, name='Bookings'))
admin.add_view(WaitlistLeadAdmin(WaitlistLead, db.session, name='Waitlist / Leads'))

# -----------------------------------------------------------------------------
# Auto-Seeding & Database Initialization Routine
# -----------------------------------------------------------------------------
def seed_default_mentors():
    """Populates realistic UIUC upperclassmen mentor profiles (Juniors & Seniors)."""
    default_mentors = [
        Mentor(
            name="Rohan Mehta",
            year="Senior (Class of '25)",
            major="Computer Science (Grainger)",
            company_or_lab="Incoming SWE @ Google | Prev @ Meta & Amazon",
            short_bio="Landed 4 FAANG offers as an international student. CS 225/374 course assistant.",
            bio="Hey! I'm a senior in CS at Grainger. Over the past 3 years, I've navigated tech recruiting from having 0 connections to securing return offers from Google and Meta. I was also a Course Assistant for CS 225 (Data Structures) and CS 374 (Algorithms). In our group chat, I'll share my exact resume template, technical interview study roadmap, and how to pick the right technical electives at UIUC.",
            tags="FAANG, LeetCode, CS 225, Course Planning, Resume Review, International Student",
            photo_url="https://images.unsplash.com/photo-1539571696357-5a69c17a67c6?w=400&h=400&fit=crop&crop=face",
            calendly_link="https://calendly.com/d/cp9n-34y/uiuc-coffee-chat",
            price=10,
            session_format="Group Chat (4-5 Students)",
            max_capacity=5,
            active=True
        ),
        Mentor(
            name="Jason Zhang",
            year="Junior (Class of '26)",
            major="Computer Science (Grainger)",
            company_or_lab="SWE Intern @ Meta | HackIllinois Director",
            short_bio="Landed sophomore & junior summer FAANG internships. Passionate about hackathons & cold outreach.",
            bio="Hey! As a junior who just went through the hyper-competitive sophomore and junior recruiting seasons, I know what recruiters look for right now. I organized HackIllinois and built side projects that bypassed resume screening filters. Happy to review resumes, share tips on cold emailing recruiters, and prep for technical phone screens.",
            tags="Meta, Sophomore Internships, HackIllinois, Cold Emailing, Side Projects",
            photo_url="https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=400&h=400&fit=crop&crop=face",
            calendly_link="https://calendly.com/d/cp9n-34y/uiuc-coffee-chat",
            price=10,
            session_format="Group Chat (4-5 Students)",
            max_capacity=5,
            active=True
        ),
        Mentor(
            name="Emily Chen",
            year="Senior (Class of '25)",
            major="CS + Statistics",
            company_or_lab="Incoming Quant Trading Analyst @ Citadel Securities",
            short_bio="Went from struggling in CS 128 to breaking into High-Frequency Trading. Probability & Brainteasers specialist.",
            bio="Hi! Breaking into Chicago/NYC quantitative trading and finance from UIUC is totally doable if you prepare early. I'll walk you through probability interview questions, brainteaser prep, which MATH & STAT electives actually matter (MATH 416, STAT 410, STAT 420), and how to stand out during fall career fairs at the ARC.",
            tags="Quant Trading, Citadel, Math/Stat Electives, Brainteasers, Career Fair",
            photo_url="https://images.unsplash.com/photo-1517841905240-472988babdf9?w=400&h=400&fit=crop&crop=face",
            calendly_link="https://calendly.com/d/cp9n-34y/uiuc-coffee-chat",
            price=12,
            session_format="Group Chat (4-5 Students)",
            max_capacity=5,
            active=True
        ),
        Mentor(
            name="Maya Patel",
            year="Junior (Class of '26)",
            major="Computer Engineering (ECE)",
            company_or_lab="Systems & Architecture Intern @ NVIDIA | ECE 220 CA",
            short_bio="ECE 220 Course Assistant. Hardware/Software systems and low-level C++ interview prep.",
            bio="ECE is tough, but low-level software and silicon systems are booming. I'll walk through how I balanced ECE 220/385 with interview prep, landing NVIDIA as a junior, and how to approach professors for undergraduate research at ECEB.",
            tags="NVIDIA, ECE 220, Low-Level C++, Hardware Systems, ECE Survival",
            photo_url="https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=400&h=400&fit=crop&crop=face",
            calendly_link="https://calendly.com/d/cp9n-34y/uiuc-coffee-chat",
            price=10,
            session_format="Group Chat (4-5 Students)",
            max_capacity=5,
            active=True
        ),
        Mentor(
            name="Marcus Vance",
            year="Senior (Class of '25)",
            major="Electrical & Computer Engineering (ECE)",
            company_or_lab="Hardware Systems Intern @ Apple | FPGA Researcher @ Siebel",
            short_bio="ECE 220/385 survivor. Published 2 research papers at UIUC labs.",
            bio="ECE at UIUC has a reputation for being intense (especially ECE 385 System-on-Chip!), but it opens incredible doors in hardware, silicon, and embedded systems. I'll share tips on getting into undergrad research labs early at Siebel/ECEB, finding faculty sponsors, and balancing grueling lab courses with internship hunting.",
            tags="ECE 385, Hardware, Apple, Undergrad Research, Siebel Lab, Lab Survival",
            photo_url="https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&h=400&fit=crop&crop=face",
            calendly_link="https://calendly.com/d/cp9n-34y/uiuc-coffee-chat",
            price=10,
            session_format="Group Chat (4-5 Students)",
            max_capacity=5,
            active=True
        ),
        Mentor(
            name="Priya Sharma",
            year="Senior (Class of '25)",
            major="Finance & Information Systems (Gies)",
            company_or_lab="Incoming Management Consultant @ Bain & Company",
            short_bio="Case interview mentor. President of premier Gies consulting organization.",
            bio="Thinking about management consulting, product strategy, or corporate finance? I came into Gies unsure of how case interviews work and went on to land Bain, BCG, and Big 4 offers. Join our small group to learn how business frats/consulting clubs recruit, how to network with UIUC alumni on LinkedIn, and how to crack case interviews.",
            tags="Gies Consulting, Bain & Co, Case Interviews, Networking, Gies Clubs",
            photo_url="https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?w=400&h=400&fit=crop&crop=face",
            calendly_link="https://calendly.com/d/cp9n-34y/uiuc-coffee-chat",
            price=10,
            session_format="Group Chat (4-5 Students)",
            max_capacity=5,
            active=True
        ),
        Mentor(
            name="Alex Kowalski",
            year="Senior (Class of '25)",
            major="Computer Science & Philosophy",
            company_or_lab="Founder @ Illini Startup (YC S24 Finalist) | AI Lab @ NCSA",
            short_bio="Built 3 side projects that got 50k+ users. Deep learning research at NCSA.",
            bio="If you're more interested in building startups, winning hackathons (HackIllinois!), and doing cutting-edge AI research than standard corporate recruiting, this session is for you. We'll talk about building side projects that get noticed, applying for grants at the Technology Entrepreneur Center, and getting compute at NCSA.",
            tags="Startups, HackIllinois, NCSA Research, Generative AI, Side Projects",
            photo_url="https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=400&h=400&fit=crop&crop=face",
            calendly_link="https://calendly.com/d/cp9n-34y/uiuc-coffee-chat",
            price=8,
            session_format="Group Chat (4-5 Students)",
            max_capacity=5,
            active=True
        ),
        Mentor(
            name="Jessica Taylor",
            year="Senior (Class of '25)",
            major="Bioengineering & Pre-Med",
            company_or_lab="Clinical Research Fellow @ Carle Illinois Med School",
            short_bio="Balancing a 3.95 GPA in STEM with MCAT prep and clinical volunteering at Carle.",
            bio="Pre-med in engineering at UIUC is notoriously challenging, but it gives you a huge analytical edge for med school admissions. In our group chat, I'll share study strategies for Orgo and BioE core classes, how to get clinical shadowing at Carle Foundation Hospital, and building a balanced 4-year timeline.",
            tags="Pre-Med, Carle Hospital, BioE, MCAT Strategy, GPA Preservation",
            photo_url="https://images.unsplash.com/photo-1580489944761-15a19d654956?w=400&h=400&fit=crop&crop=face",
            calendly_link="https://calendly.com/d/cp9n-34y/uiuc-coffee-chat",
            price=10,
            session_format="Group Chat (4-5 Students)",
            max_capacity=5,
            active=True
        )
    ]
    for m in default_mentors:
        db.session.add(m)
    db.session.commit()


def init_db():
    """Initializes tables and seeds data within app context."""
    with app.app_context():
        db.create_all()
        try:
            if Mentor.query.first() is None:
                seed_default_mentors()
        except Exception:
            db.session.rollback()
            db.create_all()
            if Mentor.query.first() is None:
                seed_default_mentors()


# Ensure DB is created on startup
init_db()

# Pre-request safeguard: inspects and auto-repairs tables if ever missing
@app.before_request
def ensure_tables_exist():
    try:
        from sqlalchemy import inspect
        inspector = inspect(db.engine)
        if not inspector.has_table('mentors'):
            init_db()
    except Exception:
        db.session.rollback()
        init_db()

# -----------------------------------------------------------------------------
# Context Processors & Template Helpers
# -----------------------------------------------------------------------------
@app.context_processor
def inject_global_vars():
    user_email = session.get('user_email')
    booking_count = 0
    if user_email:
        try:
            booking_count = Booking.query.filter_by(freshman_email=user_email).count()
        except Exception:
            booking_count = 0
    return {
        'current_user_email': user_email,
        'user_booking_count': booking_count,
        'now_year': datetime.now().year
    }

# -----------------------------------------------------------------------------
# Routes
# -----------------------------------------------------------------------------
@app.route('/')
def index():
    """Combined Homepage & Mentor Directory with Clean Major & Roast Filters."""
    selected_major = request.args.get('major', '').strip()
    selected_tag = request.args.get('tag', '').strip()
    selected_roast = request.args.get('roast', '').strip()

    query = Mentor.query.filter_by(active=True)

    if selected_major:
        query = query.filter(Mentor.major.ilike(f"%{selected_major}%"))

    if selected_tag:
        query = query.filter(Mentor.tags.ilike(f"%{selected_tag}%"))

    if selected_roast == "Dark":
        query = query.filter(Mentor.year.ilike("%Senior%"))
    elif selected_roast == "Medium":
        query = query.filter(Mentor.year.ilike("%Junior%"))

    mentor_list = query.order_by(Mentor.id.asc()).all()

    # Clean major options
    major_options = [
        ("Computer Science", "Computer Science (Grainger)"),
        ("Electrical & Computer", "Electrical & Computer Eng (ECE)"),
        ("Finance", "Gies College of Business (Finance / IS)"),
        ("Bioengineering", "Bioengineering & Pre-Med"),
        ("Statistics", "CS + Statistics / Quant")
    ]

    # Minimal popular topics
    curated_tags = ["FAANG", "Quant Trading", "Consulting", "Research"]

    return render_template(
        'index.html',
        mentors=mentor_list,
        major_options=major_options,
        selected_major=selected_major,
        curated_tags=curated_tags,
        selected_tag=selected_tag,
        selected_roast=selected_roast
    )


@app.route('/mentors')
def mentors():
    """Direct alias to the unified homepage mentors section."""
    return redirect(url_for('index', **request.args))


@app.route('/mentors/<int:mentor_id>')
def mentor_detail(mentor_id):
    """Mentor profile: Full bio, tags, pricing, details, and Calendly scheduler."""
    mentor = db.get_or_404(Mentor, mentor_id)
    recent_bookings_count = Booking.query.filter_by(mentor_id=mentor.id).count()
    return render_template(
        'mentor_detail.html',
        mentor=mentor,
        recent_bookings_count=recent_bookings_count
    )


@app.route('/book/<int:mentor_id>', methods=['GET', 'POST'])
def book(mentor_id):
    """
    Direct Booking Flow:
    Captures student details (email, name, topics), logs RSVP in DB,
    and directs them to Calendly group scheduling widget.
    """
    mentor = db.get_or_404(Mentor, mentor_id)

    if request.method == 'POST':
        freshman_name = request.form.get('freshman_name', '').strip()
        freshman_email = request.form.get('freshman_email', '').strip().lower()
        freshman_major = request.form.get('freshman_major', '').strip()
        questions_topics = request.form.get('questions_topics', '').strip()

        if not freshman_name or not freshman_email:
            flash("Please enter both your name and email to reserve your spot.", "error")
            return redirect(url_for('book', mentor_id=mentor_id))

        # Record booking in SQLite
        booking = Booking(
            mentor_id=mentor.id,
            freshman_name=freshman_name,
            freshman_email=freshman_email,
            freshman_major=freshman_major if freshman_major else "Underclassman / First-Year",
            questions_topics=questions_topics,
            status="Confirmed"
        )
        db.session.add(booking)
        db.session.commit()

        # Save email in session for passwordless lookup
        session['user_email'] = freshman_email
        session['user_name'] = freshman_name

        flash(f"🎉 Spot reserved with {mentor.name}! Pick your preferred time slot below.", "success")
        return redirect(url_for('mentor_detail', mentor_id=mentor.id, booked='true', booking_id=booking.id))

    # GET request - prefill if in session
    prefill_name = session.get('user_name', '')
    prefill_email = session.get('user_email', '')

    return render_template(
        'book_intent.html',
        mentor=mentor,
        prefill_name=prefill_name,
        prefill_email=prefill_email
    )


@app.route('/my-sessions', methods=['GET', 'POST'])
def my_sessions():
    """
    Student's booking list:
    Zero-password magic lookup by Illinois email.
    """
    lookup_email = ""

    if request.method == 'POST':
        lookup_email = request.form.get('email', '').strip().lower()
        if lookup_email:
            session['user_email'] = lookup_email
    else:
        lookup_email = request.args.get('email', '').strip().lower() or session.get('user_email', '')

    bookings = []
    if lookup_email:
        bookings = Booking.query.filter_by(freshman_email=lookup_email).order_by(Booking.created_at.desc()).all()

    return render_template(
        'my_sessions.html',
        email=lookup_email,
        bookings=bookings
    )


@app.route('/logout-session')
def logout_session():
    """Clears current active lookup session email."""
    session.pop('user_email', None)
    session.pop('user_name', None)
    flash("You have been signed out of your sessions view.", "info")
    return redirect(url_for('index'))


@app.route('/waitlist', methods=['POST'])
def join_waitlist():
    """Captures lead / survey waitlist entries."""
    email = request.form.get('email', '').strip().lower()
    role = request.form.get('role', 'underclassman')
    interests = request.form.get('interests', '').strip()

    if not email:
        flash("Please enter a valid email address.", "error")
        return redirect(url_for('index'))

    lead = WaitlistLead(
        email=email,
        role=role,
        interest_topics=interests
    )
    db.session.add(lead)
    db.session.commit()

    flash("🚀 You're on the list! We will notify you when new coffee chats open up.", "success")
    return redirect(url_for('index'))


@app.route('/api/mentors')
def api_mentors():
    """REST API endpoint returning active mentors JSON."""
    mentors_list = Mentor.query.filter_by(active=True).all()
    data = []
    for m in mentors_list:
        data.append({
            'id': m.id,
            'name': m.name,
            'year': m.year,
            'major': m.major,
            'company_or_lab': m.company_or_lab,
            'short_bio': m.short_bio,
            'tags': m.tag_list,
            'photo_url': m.photo_url,
            'price': m.price,
            'session_format': m.session_format,
            'calendly_link': m.calendly_link
        })
    return jsonify({'mentors': data, 'count': len(data)})


# -----------------------------------------------------------------------------
# App Entry Point
# -----------------------------------------------------------------------------
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5001, debug=True)
