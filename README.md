# inkLink

Appointment scheduling for tutoring and writing centers. Tutors open time slots, students book them, and tutors write a short report after each session.

I'm building this because I tutor at a university writing center and want to understand how scheduling software like WCOnline works. This is a learning project and it is still early.

## Tech stack

- Python and Django
- SQLite for local development (Postgres planned for deployment)
- Django templates for the pages

## Run it locally

```bash
python -m venv venv
source venv/bin/activate        # on Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open http://127.0.0.1:8000/. Use http://127.0.0.1:8000/admin/ to add tutors and availability slots.

Run the tests with `python manage.py test`.

## Project layout

```
config/       Django settings and top-level URLs
scheduling/   The app: models, views, templates, tests
docs/         Data model notes
```

See [docs/data-model.md](docs/data-model.md) for how the models connect.

## Status

Working now:
- Models for profiles, availability slots, appointments and session reports
- Admin pages for all of them
- Home page listing open slots
- Login and logout
- "My appointments" page

## Roadmap

- [ ] Booking form (topic, in-person or online, draft notes)
- [ ] Stop double booking
- [ ] Cancel an appointment
- [ ] Tutor page to add their own availability
- [ ] Session report form for tutors
- [ ] Email reminders
- [ ] Student sign-up page
- [ ] Reports for admins (appointments per week, per tutor)
- [ ] Deploy with Postgres
