# Technologies and Algorithms

## Overview
Flask app for video and live (webcam/RTSP) face recognition with clickable overlays to student profiles. Offline video analysis results are cached for fast replay.

## Technology Stack

### Backend
- Flask (Python), Jinja2 templates
- OpenCV (cv2) for video capture (files, webcam, RTSP/HTTP), drawing, JPEG encoding
- face_recognition (dlib) for HOG face detection, 128‑D face embeddings, matching
- NumPy for vector math (distances)
- SQLite
  - students_data/students.db: users (reg_no/password/role) and students
  - auth.db: legacy student table retained for compatibility
- In‑memory store (LIVE_TRACKS) for latest live detections used by overlays

### Frontend
- Bootstrap 5
- Vanilla JavaScript for overlays and polling `/live_tracks`
- MJPEG streaming over HTTP (multipart/x-mixed-replace) for live images

### Storage
- static/uploads/ — uploaded videos
- student_photos/ — front/left/right student photos
- static/photos/unknowns/ — snapshots of unknown faces (offline analysis)
- track_cache/*.json — cached detections for uploaded videos

## Core Algorithms

### 1) Face Detection
- HOG detector via `face_recognition.face_locations(..., model='hog')`
- `number_of_times_to_upsample=0` in live mode for speed
- CPU‑friendly and real‑time capable on typical laptops

### 2) Face Encoding
- 128‑D embeddings via `face_recognition.face_encodings(rgb_frame, face_locations)`
- Uses dlib’s ResNet model under the hood

### 3) Face Recognition
- For each detected face:
  - `compare_faces(known_encodings, face_encoding)` → boolean matches
  - `face_distance(known_encodings, face_encoding)` → Euclidean distances
- Best match = argmin(distance) when any boolean match is True; otherwise `UNKNOWN`
- Known encodings loaded from `student_photos/` and legacy `static/photos/`

### 4) Unknown Handling (offline video)
- Prevent duplicate unknown snapshots by checking embedding distance < ~0.6 to previous unknowns

### 5) Performance Optimizations (live)
- Frame stride: process every Nth frame (`LIVE_FRAME_STRIDE`, default 2)
- Downscaling before detection (`LIVE_DOWNSCALE`, default 0.5), then rescale boxes
- Requested capture size 640×480 (`LIVE_WIDTH`, `LIVE_HEIGHT`) to maintain FPS
- Offline analysis cached to JSON for quick reload

### 6) Normalized Overlays
- Generators publish normalized boxes `[x,y,w,h]` in `[0,1]` to `LIVE_TRACKS`
- `/live_tracks` returns latest boxes for `webcam` or `cctv::{src}`
- Frontend draws boxes on a canvas over the MJPEG image and navigates to `/student/{reg_no}` on click

## Architecture & Flow

1) Users & Students
- Login via `DataManager.verify_user()`; session stores `reg_no` and `role`
- Student data in SQLite; photos on disk

2) Offline Video
- Upload → `static/uploads/`
- On view/API request, process and cache → `track_cache/*.json`
- `video_stream.html` renders video and uses API/cache for overlays

3) Live Webcam
- `/webcam_feed` → `generate_webcam_frames()` (capture → resize → detect/encode/match → draw → JPEG → MJPEG)
- Publishes boxes to `LIVE_TRACKS['webcam']`; `webcam_stream.html` polls `/live_tracks?source=webcam`

4) Live CCTV
- `/cctv_feed?src=rtsp_or_http_url` → `generate_stream_frames(source)`
- Same pipeline; publishes to `LIVE_TRACKS['cctv::{src}']`
- `cctv_stream.html` polls `/live_tracks?source=cctv&src=...`

## Configuration (Environment Variables)
- `WEBCAM_DEVICE_INDEX` — which camera to open (default 0)
- `LIVE_FRAME_STRIDE` — process every Nth frame (default 2)
- `LIVE_DOWNSCALE` — downscale factor 0–1 (default 0.5)
- `LIVE_WIDTH`, `LIVE_HEIGHT` — requested capture resolution (default 640, 480)

Windows PowerShell examples:
```powershell
$env:LIVE_FRAME_STRIDE=3; $env:LIVE_DOWNSCALE=0.4; python cctv\app.py
$env:WEBCAM_DEVICE_INDEX=1; python cctv\app.py
```

## Security Notes
- Demo uses plaintext passwords. For production:
  - Hash passwords (`generate_password_hash`/`check_password_hash`)
  - Enforce strong password policies and HTTPS
  - Restrict RTSP access and network exposure

## Limitations & Future Work
- HOG less accurate than CNN; consider GPU/CNN for higher accuracy
- Add multi-object tracking (SORT/DeepSORT) to stabilize IDs
- Persist/manage embeddings; add re-enroll/update workflows
- Replace polling with WebSockets for lower-latency overlays

## References
- Flask: https://flask.palletsprojects.com/
- OpenCV: https://opencv.org/
- face_recognition: https://github.com/ageitgey/face_recognition
- dlib: http://dlib.net/
- Bootstrap 5: https://getbootstrap.com/
