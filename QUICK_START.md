# BLOOD – Quick Start Guide

## ⚡ 30-Second Setup

### 1. Install & Run
```bash
cd c:\PROJECT\Blood Bridge Project\BLOODBANK
pip install -r requirements.txt
python app.py
```

### 2. Open Browser
```
http://127.0.0.1:5000
```

### 3. Start Testing
- Home → Register → Choose Role → Fill Form
- Login with credentials
- Use dashboard based on role

---

## 🧪 Quick Test Scenario

### Donor
1. Register: John, john@donor.com, O+, password
2. Login
3. See compatible blood requests
4. Click "Accept Donation"
5. Confirm

### Requestor
1. Register: Jane, jane@patient.com, AB-, password
2. Login
3. Create Request (AB-, 2 units)
4. See "AI Recommended Compatible Donors"
5. View donors

---

## 📁 Project Structure

```
BLOODBANK/
├── app.py                 → Flask application with AI engine
├── requirements.txt       → Flask 2.3.3, Werkzeug 2.3.7
├── README.md              → Full documentation
├── SETUP_GUIDE.md         → Setup & testing guide
├── PROJECT_COMPLETION_SUMMARY.md → Project status
├── templates/             → 11 HTML files
└── static/css/            → Complete styling
```

---

## 🎯 Key Features

| Feature | Status |
|---|---|
| User Registration (2 roles) | ✅ |
| User Login with Sessions | ✅ |
| Blood Request Creation | ✅ |
| Donation Workflow | ✅ |
| AI Blood Compatibility | ✅ |
| Donation History | ✅ |
| In-Memory Storage | ✅ |
| Responsive UI | ✅ |

---

## 🤖 AI Engine

Automatically filters donors by blood compatibility:

```
O+ ← O+, O-
O- ← O-
A+ ← A+, A-, O+, O-
A- ← A-, O-
B+ ← B+, B-, O+, O-
B- ← B-, O-
AB+ ← All 8 types
AB- ← AB-, A-, B-, O-
```

Applied automatically in:
- Donor dashboard (compatible requests)
- Requestor dashboard (compatible donors)
- Donation acceptance (validation)

---

## 🔗 Key Routes

```
/ → Home
/register-type → Choose registration role
/login-type → Choose login role
/dashboard → User dashboard
/request → Create blood request
/donors → View compatible donors
/donate-blood/<id> → Accept donation
/logout → Logout
```

---

## 📊 Data Stored (In-Memory)

```python
users = {email: {id, name, email, password_hash, blood_group, role}}
requests_list = [{id, blood_group, units, requestor_email, donor_email, status, timestamp}]
donation_history = {donor_email: [{request_id, blood_group, requestor_email, date_time}]}
```

---

## 🔐 Security

- ✅ SHA256 password hashing
- ✅ Flask sessions
- ✅ Login required decorator
- ✅ Role-based access control
- ✅ Input validation

---

## 🐛 Common Issues

| Issue | Solution |
|---|---|
| Port 5000 in use | Change port in app.py line 462 |
| ModuleNotFoundError | `pip install -r requirements.txt` |
| CSS not loading | Check `static/css/style.css` exists |
| Donor not seeing requests | Check blood type compatibility rules |

---

## 📖 Documentation Files

- **README.md** - Project overview & features
- **SETUP_GUIDE.md** - Detailed setup & testing
- **PROJECT_COMPLETION_SUMMARY.md** - Project status
- **This file** - Quick reference

---

## ✅ Verification

All files created:
- ✅ app.py (450+ lines)
- ✅ 11 HTML templates
- ✅ style.css (1000+ lines)
- ✅ requirements.txt
- ✅ 3 documentation files

All features implemented:
- ✅ Core functionality
- ✅ AI compatibility engine
- ✅ User management
- ✅ Dashboard
- ✅ Security

---

## 🎉 Status: READY TO RUN

No missing files. No missing functionality. Fully working application.

```bash
python app.py
# Visit http://127.0.0.1:5000
```

---

**BLOOD – Blood Bank Application v1.0**  
**Milestone 1 - Local Development**  
**January 2026**
