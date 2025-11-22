# Face Recognition Attendance System

A real-time face recognition attendance system built with OpenCV, Streamlit, and machine learning. Capture faces, train a KNN classifier, and automatically mark attendance when faces are detected.

## Features

✅ **Real-time Face Detection** - Uses Haar Cascade classifier for fast face detection  
✅ **Face Registration** - Capture multiple face samples per person  
✅ **KNN Classification** - Identifies registered faces with K-Nearest Neighbors  
✅ **Attendance Logging** - Automatically records attendance with timestamps  
✅ **Streamlit Dashboard** - View and manage attendance records by date  
✅ **Auto-refresh** - Real-time updates in the dashboard  
✅ **Speech Feedback** - Audio confirmation when attendance is marked (Windows)  

## Project Structure

```
.
├── app.py                          # Streamlit dashboard for viewing attendance
├── add_faces.py                    # Script to register new faces
├── test.py                         # Main face recognition & attendance marking system
├── data/
│   ├── haarcascade_frontalface_default.xml  # Pre-trained cascade classifier
│   ├── faces_data.pkl             # Stored face feature vectors (generated after registration)
│   └── names.pkl                  # Mapping of face indices to names (generated after registration)
├── Attendance/
│   └── Attendance_DD-MM-YYYY.csv  # Daily attendance records
└── requirements.txt               # Python dependencies
```

## Installation

### Prerequisites
- Python 3.8 or higher
- Webcam access
- Windows (for audio feedback in test.py)

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/face_recognition_project.git
   cd face_recognition_project
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\Activate.ps1          # Windows PowerShell
   # or
   source .venv/bin/activate           # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```

## Usage

### Step 1: Register Faces

Run the face capture script:
```bash
python add_faces.py
```

- Enter your name when prompted
- Face the webcam with clear lighting
- System captures 100 face samples automatically (every 10 frames)
- Press `q` to finish capturing

The script generates:
- `data/faces_data.pkl` - Face feature vectors
- `data/names.pkl` - Name mappings

### Step 2: Run Attendance System

Start face recognition and attendance marking:
```bash
python test.py
```

**Controls:**
- Press `o` - Mark attendance for detected face
- Press `q` - Exit application

Attendance records are saved to `Attendance/Attendance_DD-MM-YYYY.csv`

### Step 3: View Attendance Dashboard

Launch the Streamlit web dashboard:
```bash
python -m streamlit run app.py
```

Then:
- Open browser to `http://localhost:8501`
- Use the date picker in the sidebar to select any date
- View attendance records, statistics, and entry times
- Dashboard auto-refreshes every 2 seconds

## How It Works

### 1. Face Detection
Uses OpenCV's Haar Cascade classifier to detect faces in real-time.

### 2. Face Feature Extraction
Captured face images are resized to 50×50 pixels and flattened into feature vectors.

### 3. Model Training
K-Nearest Neighbors (KNN) classifier trained on all registered face features with k=5 neighbors.

### 4. Recognition & Attendance
- Detected faces are compared against trained model
- Predicted name is displayed on bounding box
- Press `o` to record attendance with timestamp
- Records saved to CSV with name and time

### 5. Dashboard
Streamlit app reads attendance CSVs and displays:
- Attendance count for selected date
- Entry times (first and last)
- Unique attendee count
- Full attendance records table

## File Descriptions

| File | Purpose |
|------|---------|
| `app.py` | Streamlit dashboard for viewing attendance records |
| `add_faces.py` | Face registration - captures and stores face data |
| `test.py` | Main attendance system - detects faces and marks attendance |
| `requirements.txt` | Python package dependencies |
| `.gitignore` | Exclude venv, pickle files, and local data from Git |

## Troubleshooting

### "missing ScriptRunContext" warning
- Always run the app with `python -m streamlit run app.py`
- Do NOT run `python app.py` directly

### Face detection not working
- Ensure good lighting in your environment
- Position your face clearly in front of the webcam
- Check that OpenCV is installed: `python -c "import cv2; print(cv2.__version__)"`

### Attendance not being recorded
- Make sure faces are registered first (run `add_faces.py`)
- Press `o` when a face is detected and the name appears
- Check that the `Attendance/` folder exists

### ImportError for cv2
```bash
python -m pip install opencv-python
```

### No attendance file created
- The `Attendance/` folder is created automatically on first attendance record
- Make sure you have write permissions in the project directory

## Dependencies

- **streamlit** - Web dashboard framework
- **pandas** - Data manipulation and CSV handling
- **opencv-python** - Computer vision and face detection
- **scikit-learn** - KNN classification
- **numpy** - Numerical computations
- **pywin32** - Windows text-to-speech (Windows only)

## Future Enhancements

- [ ] Add attendance statistics and charts
- [ ] Export attendance reports to PDF/Excel
- [ ] Add face encoding (deep learning) instead of pixel-based features
- [ ] Support for multiple camera angles
- [ ] Database integration (SQLite/PostgreSQL)
- [ ] Web-based face registration
- [ ] Real-time notifications

## License

This project is open source and available under the MIT License.

## Support

For issues or questions:
1. Check the Troubleshooting section above
2. Verify all dependencies are installed: `pip list`
3. Ensure your Python version is 3.8+: `python --version`
4. Create an issue on GitHub with error details and traceback