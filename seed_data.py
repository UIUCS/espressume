"""
Seed script to populate database with realistic UIUC upperclassmen mentors (Juniors & Seniors),
tags, research labs, companies, and sample coffee chats.
"""
from app import app, db, Mentor, Booking, WaitlistLead

def seed():
    with app.app_context():
        # Clean slate for seeding
        db.drop_all()
        db.create_all()

        mentors = [
            Mentor(
                name="Rohan Mehta",
                year="Senior (Class of '25)",
                major="Computer Science (Grainger)",
                company_or_lab="Incoming SWE @ Google | Prev @ Meta & Amazon",
                short_bio="4 FAANG offers as an international student. CS 225 & 374 course assistant.",
                bio="CS senior at Grainger. Prev intern at Meta and Amazon; incoming to Google. CS 225 and CS 374 course assistant. In this chat, I'll share my resume template, technical interview prep roadmap, and how to select 400-level CS electives.",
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
                short_bio="Landed sophomore & junior FAANG internships. Hackathons & outreach.",
                bio="CS junior at Grainger. SWE intern at Meta and HackIllinois director. Happy to review resumes, share tips on cold outreach to recruiters, and prep for technical phone screens.",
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
                short_bio="High-frequency trading analyst. Probability & brainteaser prep specialist.",
                bio="CS + Statistics senior. Incoming quant trading analyst at Citadel Securities. Ask me about probability interview questions, brainteasers, high-yield MATH/STAT electives (MATH 416, STAT 410), and career fair preparation.",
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
                short_bio="ECE 220 Course Assistant. Hardware systems and low-level C++ prep.",
                bio="Computer Engineering junior. Systems intern at NVIDIA and ECE 220 CA. Ask me about low-level software interviews, balancing ECE 220/385 workloads, and undergraduate research at ECEB.",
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
                short_bio="ECE 385 survivor. Published 2 research papers at Siebel/ECEB labs.",
                bio="ECE senior. Hardware intern at Apple and researcher at Siebel Center. Ask me about finding faculty research sponsors, hardware interview prep, and balancing lab courses.",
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
                short_bio="Case interview coach. President of premier Gies consulting group.",
                bio="Finance & Information Systems senior at Gies. Incoming consultant at Bain & Company. Ask me about case interview prep, business fraternity recruiting, and networking with UIUC alumni.",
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
                short_bio="Built 3 projects with 50k+ users. Deep learning research at NCSA.",
                bio="CS & Philosophy senior. Founder (YC S24 Finalist) and researcher at NCSA AI Lab. Ask me about building side projects that get noticed, winning hackathons, and getting compute grants.",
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
                short_bio="3.95 STEM GPA. Balancing MCAT prep and clinical hours at Carle.",
                bio="Bioengineering & Pre-Med senior. Clinical research fellow at Carle Illinois College of Medicine. Ask me about study strategies for Orgo and BioE core classes, getting clinical shadowing at Carle, and 4-year pre-med planning.",
                tags="Pre-Med, Carle Hospital, BioE, MCAT Strategy, GPA Preservation",
                photo_url="https://images.unsplash.com/photo-1580489944761-15a19d654956?w=400&h=400&fit=crop&crop=face",
                calendly_link="https://calendly.com/d/cp9n-34y/uiuc-coffee-chat",
                price=10,
                session_format="Group Chat (4-5 Students)",
                max_capacity=5,
                active=True
            )
        ]

        for m in mentors:
            db.session.add(m)
        db.session.commit()

        # Add sample bookings
        sample_bookings = [
            Booking(
                mentor_id=mentors[0].id,
                freshman_name="David Zhang",
                freshman_email="davidz2@illinois.edu",
                freshman_major="Freshman CS",
                questions_topics="CS 128 & CS 225 scheduling and freshman internship recruiting roadmap.",
                status="Confirmed"
            ),
            Booking(
                mentor_id=mentors[1].id,
                freshman_name="Sarah Miller",
                freshman_email="smiller4@illinois.edu",
                freshman_major="Sophomore CS + Econ",
                questions_topics="Tips on cold outreach to tech recruiters and sophomore internship interviews.",
                status="Confirmed"
            )
        ]

        for b in sample_bookings:
            db.session.add(b)

        # Add sample waitlist lead
        db.session.add(WaitlistLead(
            email="student28@illinois.edu",
            role="underclassman",
            interest_topics="Pre-law, Transferring into CS, Research at Grainger"
        ))

        db.session.commit()
        print(f"Successfully seeded {len(mentors)} upperclassmen mentors (juniors & seniors).")

if __name__ == '__main__':
    seed()
