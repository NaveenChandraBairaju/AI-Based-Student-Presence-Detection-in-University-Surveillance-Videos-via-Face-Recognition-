# 🚀 UVPAS CCTV System - Quick Start Guide

## ⚡ Get Started in 3 Steps

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the System
```bash
python app.py
```

### 3. Access the Application
Open your browser and go to: **http://localhost:5000**

## 🔑 Demo Login Credentials

### Faculty Access
- **Username**: `PSBCSE`
- **Password**: `faculty@123`
- **Features**: Upload videos, analyze footage, view student data

### Student Access  
- **Username**: `99220041142`
- **Password**: `student@123`
- **Features**: Upload photos, view profile, update information

## 🎯 What's New in This Version

### ✅ **Student Self-Service Photo Upload**
- **Students upload their own photos** through their dashboard
- **3-Side Photo System**: Front, left, and right side photos
- **Automatic Organization**: Photos saved by registration number
- **Enhanced Recognition**: Better face recognition accuracy

### ✅ **Green Box Face Detection**
- Green boxes around detected faces in videos
- Hover over boxes to see student details
- Click boxes to view student profiles

### ✅ **Interactive Video Analysis**
- Real-time face detection and recognition
- Detailed information display on hover
- Clickable student profile links

### ✅ **Enhanced Student Portal**
- Modern, responsive student dashboard
- **Photo upload interface** for 3-side photos
- Profile editing capabilities
- Photo gallery display

### ✅ **Improved Faculty Dashboard**
- View all students and their photos
- Upload and analyze CCTV videos
- Student management tools
- Enhanced user experience

## 📸 How Students Upload Their Own Photos

### Step 1: Student Login
- Use credentials: `99220041142` / `student@123`

### Step 2: Upload Photos
- Go to "Upload Your Photos (3 Sides)" section
- Upload photos:
  - **Front Photo** (Required): Clear front-facing photo
  - **Left Side Photo** (Optional): Left profile view
  - **Right Side Photo** (Optional): Right profile view

### Step 3: Photos are Automatically Organized
- Files saved as: `{regno}_front.jpg`, `{regno}_left.jpg`, `{regno}_right.jpg`
- Example: `99220041142_front.jpg`

## 🎥 How Faculty Analyze Videos

### Step 1: Faculty Login
- Use credentials: `PSBCSE` / `faculty@123`

### Step 2: Upload Video
- Go to "Upload Past CCTV / Mobile Footage"
- Select video file and click "Upload & Analyze"

### Step 3: View Analysis Results
- Green boxes appear around detected faces
- Hover over boxes to see student information
- Click boxes to view full student profiles

### Step 4: Review Results
- Check detection summary statistics
- View detailed detection log
- Access student profiles via hyperlinks

## 🔧 System Requirements

- **Python**: 3.8 or higher
- **RAM**: 4GB+ recommended for video processing
- **Storage**: Space for photos and videos
- **OS**: Windows, macOS, or Linux

## 🚨 Troubleshooting

### Common Issues & Solutions

**1. Face Recognition Not Working**
- Ensure students have uploaded clear, well-lit photos
- Check if photos are properly uploaded in student dashboard
- Verify face_recognition library is installed

**2. Video Upload Fails**
- Check file format (MP4, AVI, MOV, MKV)
- Ensure file size is reasonable
- Check file permissions

**3. Login Issues**
- Verify credentials are correct
- Check if database is properly initialized
- Restart the application if needed

**4. Performance Issues**
- Close other applications to free up RAM
- Use smaller video files for testing
- Check system resources

## 📱 Browser Compatibility

- **Chrome**: ✅ Recommended
- **Firefox**: ✅ Supported
- **Safari**: ✅ Supported
- **Edge**: ✅ Supported

## 🆘 Need Help?

1. **Check the logs** in your terminal/console
2. **Verify all dependencies** are installed correctly
3. **Check file permissions** for upload directories
4. **Restart the application** if issues persist

## 🎉 You're Ready!

The system is now fully functional with all the requested features:
- ✅ **Student self-service photo upload** (3 sides)
- ✅ Green box face detection
- ✅ Interactive video analysis
- ✅ Student profile hyperlinks
- ✅ Enhanced student portal
- ✅ Modern, responsive interface

**Students upload their own photos, faculty analyze videos!** 🎉

Start exploring the features and enjoy your enhanced CCTV analysis system!
