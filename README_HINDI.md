# Praveen Child Care — Professional bilingual website

## Features
- Hindi / English language switch (session-based)
- Responsive professional layout for mobile and desktop
- Home, Doctor, Vaccination, Child Care, FAQ and Contact pages
- Clinic phone links and address / timing information
- Video section placeholder; actual approved MP4 files must be added separately

## Local run (Windows)
```bat
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## Render
Build command: `pip install -r requirements.txt`
Start command: `gunicorn app:app`

## Add AI presenter videos
Only add videos created with permission and reviewed by the clinic. Put approved MP4 files in `static/video/` and then update the video placeholder in `templates/index.html` with a `<video controls>` element. Clearly label presenters as AI-generated; do not imply they are the actual doctor.

## Before public use
Doctor/clinic must verify the name, qualifications, experience, phone numbers, address, timings and every medical statement. This site is educational only, not diagnosis or treatment. The current video area is a placeholder; no video files are included.
