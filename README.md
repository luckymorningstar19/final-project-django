# Coursework — Course Management System

A small Django app for managing courses, instructors, and student enrollments.
Built for the Django final project: models & relations, views & URLs, templates,
forms, and authentication.

## Project structure

```
coursemgmt/
├── coursemgmt/       # project settings, root urls.py
├── courses/          # Instructor, Category, Course models + course/instructor views
├── accounts/         # Student model, register/login/profile views
├── enrollments/      # Enrollment model, EnrollmentForm, enroll/edit/cancel views
├── templates/         # base.html (shared layout)
├── static/css/        # style.css
└── manage.py
```

**Why this split:** `courses` owns the catalog data (instructors, categories,
courses) that anyone can browse. `accounts` owns everything about being a
logged-in student (registration, login, profile). `enrollments` owns the
many-to-many relationship between students and courses, and is the only app
that requires login. Keeping enrollment logic separate from both the catalog
and the account app keeps each app focused on one job.

## Models & relations

- **Instructor** — plain descriptive model, no user account. Managed via Admin.
- **Category** — bonus model for grouping/filtering courses.
- **Course** — `ForeignKey` to `Instructor` (one instructor, many courses) and
  `ForeignKey` to `Category` (optional).
- **Student** — `OneToOneField` to Django's `User`.
- **Enrollment** — `ForeignKey` to `Student` + `ForeignKey` to `Course`
  (many-to-many via a through-style model), with a `UniqueConstraint` so a
  student can't enroll in the same course twice.

## Setup

```bash
# from inside the coursemgmt/ folder
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser   # for the Django Admin

# optional: adds 2 instructors, 3 courses, 2 categories, and a demo student
# (username "jane", password "password123") so there's something to click through
python manage.py seed_demo

python manage.py runserver
```

Then visit:
- `http://127.0.0.1:8000/` — course catalog
- `http://127.0.0.1:8000/admin/` — manage instructors, courses, categories
- `http://127.0.0.1:8000/accounts/register/` — create a student account

## Feature checklist

- **Setup** — single project, three focused apps, runs cleanly (`manage.py check`
  reports zero issues).
- **Models & relations** — all five relations described above; all models
  registered in Admin with useful `list_display`/`search_fields`.
- **Views & URLs** — course list (with search + instructor/category filters),
  course detail (instructor + roster), each view has its own named URL, all
  use `render()` / `get_object_or_404()`.
- **Templates** — every page extends `base.html`; empty states for "no
  courses" and "not enrolled in anything yet"; custom CSS (no bare
  Bootstrap-default look).
- **Forms** — `EnrollmentForm` (a `ModelForm`) powers both the enroll page and
  the edit page; every form includes `{% csrf_token %}`; every successful
  submit redirects (never a bare response).
- **Accounts** — register (always creates a `Student`), login, logout, navbar
  shows the current user or Login/Register links, profile page lists the
  student's enrollments.
- **Protecting pages** — `enroll`, `enrollment_edit`, and `enrollment_cancel`
  are `@login_required` (anonymous visitors are redirected to login);
  edit/cancel look up the enrollment scoped to `student__user=request.user`,
  so one student can never reach another student's enrollment.
- **Bonus** — `Category` model + filter; instructor detail page listing their
  courses; a `UniqueConstraint` blocks double-enrollment at the database
  level (backed up by a friendly form error).

## Notes

- The "Advanced" bonus (turning `Instructor` into a real login-capable user,
  like `Student`) was intentionally left out, since the brief says
  instructors are managed through the Admin only — happy to add it if you'd
  like instructors to log in and manage their own courses.
