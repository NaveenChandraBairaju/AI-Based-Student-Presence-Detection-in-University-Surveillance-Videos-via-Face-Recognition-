# 🚨 Troubleshooting Guide - UVPAS CCTV System

## ⚠️ **Common Issues & Solutions**

### **1. Website Not Loading / Stopping**

**Problem**: Website stops loading or doesn't respond

**Solutions**:
1. **Check if Flask is running**:
   ```bash
   # In terminal, you should see:
   # * Running on http://127.0.0.1:5000
   # * Debug mode: on
   ```

2. **Restart the system**:
   ```bash
   # Stop current process (Ctrl+C)
   # Then restart:
   python app.py
   ```

3. **Check port conflicts**:
   - Make sure no other application is using port 5000
   - Try a different port if needed

### **2. Login Issues**

**Problem**: Cannot login or getting errors

**Solutions**:
1. **Use correct credentials**:
   - **Faculty**: `PSBCSE` / `faculty@123`
   - **Student**: `99220041142` / `student@123`

2. **Clear browser cache**:
   - Press `Ctrl+Shift+Delete`
   - Clear cookies and cache

3. **Check database**:
   - Ensure `students_data/students.db` exists
   - Restart the application

### **3. Photo Upload Not Working**

**Problem**: Students cannot upload photos

**Solutions**:
1. **Check file permissions**:
   - Ensure `student_photos/` folder is writable
   - Check file size limits

2. **File format issues**:
   - Use JPG, PNG, or JPEG files
   - Ensure files are valid images

3. **Browser compatibility**:
   - Use Chrome, Firefox, or Edge
   - Update browser to latest version

### **4. Video Analysis Problems**

**Problem**: Videos not analyzing or face detection failing

**Solutions**:
1. **Check video format**:
   - Use MP4, AVI, MOV, or MKV files
   - Ensure videos have clear faces

2. **System resources**:
   - Close other applications
   - Ensure sufficient RAM (4GB+ recommended)

3. **Face recognition library**:
   ```bash
   pip install face_recognition==1.3.0
   ```

### **5. Dashboard Not Loading**

**Problem**: Faculty or student dashboard not accessible

**Solutions**:
1. **Check session**:
   - Ensure you're logged in
   - Try logging out and back in

2. **Route issues**:
   - Check if all templates exist
   - Verify route definitions in `app.py`

3. **Database connection**:
   - Check if `data_manager.py` is working
   - Verify database files exist

## 🔧 **Quick Fix Commands**

### **Restart System**
```bash
# Stop current process
Ctrl+C

# Restart
python app.py
```

### **Check Dependencies**
```bash
pip install -r requirements.txt
```

### **Test System**
```bash
python test_system.py
```

### **Check Files**
```bash
# Windows
dir templates
dir static

# Linux/Mac
ls templates
ls static
```

## 📱 **Browser Issues**

### **Chrome/Firefox Not Working**
1. **Clear cache and cookies**
2. **Disable extensions temporarily**
3. **Try incognito/private mode**
4. **Update browser**

### **Mobile Issues**
1. **Use desktop mode**
2. **Check screen orientation**
3. **Ensure stable internet connection**

## 🗄️ **Database Issues**

### **Student Data Missing**
1. **Check `students_data/students.db`**
2. **Verify `data_manager.py` is working**
3. **Restart application**

### **Photo Storage Issues**
1. **Check `student_photos/` folder**
2. **Verify file permissions**
3. **Ensure sufficient disk space**

## 🚀 **Getting Started Checklist**

### **Before Starting**
- [ ] Python 3.8+ installed
- [ ] All dependencies installed
- [ ] Database files exist
- [ ] Photo folders created

### **Starting the System**
1. **Open terminal/command prompt**
2. **Navigate to project folder**
3. **Run**: `python app.py`
4. **Open browser**: `http://localhost:5000`
5. **Login with demo credentials**

### **Testing Features**
1. **Student login** → Upload photos
2. **Faculty login** → Upload videos
3. **Video analysis** → Check face detection
4. **Student management** → View all students

## 🆘 **Still Having Issues?**

### **Check Logs**
- Look at terminal output for error messages
- Check browser console (F12) for JavaScript errors

### **Common Error Messages**
- **"No module named..."** → Install missing dependency
- **"Port already in use"** → Change port or stop other app
- **"Database locked"** → Restart application
- **"Template not found"** → Check template files exist

### **Reset System**
1. **Stop application** (Ctrl+C)
2. **Delete cache files** (if any)
3. **Restart application**: `python app.py`
4. **Clear browser cache**

## 📞 **Support**

If you're still experiencing issues:

1. **Check this troubleshooting guide**
2. **Run system test**: `python test_system.py`
3. **Check error messages in terminal**
4. **Verify all files are present**
5. **Restart the system**

---

**Remember**: The system is designed to be robust and user-friendly. Most issues can be resolved by following these steps! 🎉
