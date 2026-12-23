# Praveen Child Care — Website

## Windows 10 par local run
1. Python 3 install karein.
2. ZIP extract karein.
3. Project folder me Command Prompt kholein.
4. Ye commands chalayein:

```bat
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

5. Browser me `http://127.0.0.1:5000` kholein.

## GitHub par upload
Repository `Praveen-child-care` kholein → Add file → Upload files.
ZIP ko pehle extract karein; extracted folder ke andar ki files/folders upload karein.
`app.py`, `content.py`, `requirements.txt`, `render.yaml` repository ke root me hone chahiye.
Commit changes karein.

## Render par deploy
1. Render dashboard kholein aur GitHub connect karein.
2. New + → Web Service → `Praveen-child-care` repository select karein.
3. Runtime: Python; Build Command: `pip install -r requirements.txt`;
   Start Command: `gunicorn app:app`.
4. Deploy karein. Successful deployment par Render public URL dega.

## Important before public launch
- Doctor se name, qualifications, experience, address, phone numbers aur timings verify karayein.
- Har medical text ko doctor se approve karayein.
- Is starter website me patient data collection ya online diagnosis nahi hai.
- Videos abhi add nahi kiye gaye hain. Doctor ki permission ke bina unka face/voice clone na karein.
- Free hosting me sleep/availability limits ho sakti hain; clinic ke critical use ke liye reliability check karein.
