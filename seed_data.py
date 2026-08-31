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
                questions_topics="How should I structure my CS 128 & CS 225 schedule? When should I start applying for freshman internships?",
                status="Confirmed"
            ),
            Booking(
                mentor_id=mentors[1].id,
                freshman_name="Sarah Miller",
                freshman_email="smiller4@illinois.edu",
                freshman_major="Sophomore CS + Econ",
                questions_topics="Tips on cold emailing recruiters and landing sophomore internships.",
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
