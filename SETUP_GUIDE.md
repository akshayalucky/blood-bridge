# BLOOD – Blood Bank Application
## Complete Setup & Testing Guide

### Project Status: ✅ COMPLETE

All files have been generated and are ready to use. This document provides step-by-step instructions for running the application.

---

## 📁 Project Structure Verification

```
BLOODBANK/
├── app.py                          ✅ Flask application with AI engine
├── requirements.txt                ✅ Python dependencies
├── README.md                       ✅ Project documentation
│
├── templates/                      ✅ Jinja2 HTML templates
│   ├── base.html                   ✅ Base template with navigation
│   ├── index.html                  ✅ Home page
│   ├── register_type.html          ✅ Registration role selection
│   ├── register.html               ✅ Registration form
│   ├── login_type.html             ✅ Login role selection
│   ├── login.html                  ✅ Login form
│   ├── dashboard.html              ✅ Role-specific dashboard
│   ├── request.html                ✅ Create blood request
│   ├── donors.html                 ✅ View compatible donors
│   ├── donor_profile.html          ✅ Donor profile & history
│   └── confirmation.html           ✅ Donation confirmation
│
└── static/                         ✅ Static files
    └── css/
        └── style.css               ✅ Complete styling
```

---

## 🚀 Installation Steps

### Step 1: Navigate to Project Directory
```bash
cd c:\PROJECT\Blood Bridge Project\BLOODBANK
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# For Mac/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

**Expected Output:**
```
Successfully installed Flask-2.3.3 Werkzeug-2.3.7
```

### Step 4: Run the Application
```bash
python app.py
```

**Expected Output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

### Step 5: Access the Application
Open your web browser and navigate to:
```
http://127.0.0.1:5000
```

You should see the BLOOD home page with the application logo and features.

---

## 🧪 Testing the Application

### Test Case 1: Donor Registration & Login

**Steps:**
1. Go to Home → Register → Select "Donor"
2. Enter:
   - Name: John Donor
   - Email: john@donor.com
   - Blood Group: O+
   - Password: password123
   - Confirm Password: password123
3. Click "Register"
4. Expected: Success message, redirected to login
5. Login with the same credentials
6. Expected: Redirect to Dashboard showing donor view

### Test Case 2: Requestor Registration & Blood Request

**Steps:**
1. Go to Home → Register → Select "Requestor"
2. Enter:
   - Name: Jane Patient
   - Email: jane@patient.com
   - Blood Group: AB-
   - Password: password456
   - Confirm Password: password456
3. Click "Register"
4. Login with credentials
5. Click "Create Blood Request"
6. Select: Blood Group: AB-, Units: 2
7. Submit
8. Expected: Request created, visible in dashboard

### Test Case 3: AI Compatibility Matching

**Steps (Prerequisites: One donor O+ and one requestor O+)**
1. Login as donor with O+ blood group
2. Go to Dashboard
3. Expected: See "Blood Requests for You" section showing compatible requests
4. Login as requestor
5. Go to Dashboard
6. Expected: "AI Recommended Compatible Donors" shown for requests

### Test Case 4: Donation Workflow

**Steps (Prerequisites: Active blood request from Case 2)**
1. Login as John Donor (O+ blood type)
2. If O+ requestor exists: Should see their request (NOT O- or other incompatible)
3. Click "Accept Donation"
4. Verify blood group compatibility message
5. Click "Confirm Donation"
6. Expected: Status updates to "ACCEPTED", donation added to history
7. Logout and login as requestor
8. Expected: Request status shows "CONFIRMED"

### Test Case 5: Donor Profile & History

**Steps (Prerequisites: Completed donation from Case 4)**
1. Login as any user
2. Go to Dashboard → View Compatible Donors
3. Click on a donor's name
4. Expected: Profile shows donor info and donation history
5. History should list all completed donations with:
   - Blood group
   - Requestor email
   - Date & time

### Test Case 6: Session & Logout

**Steps:**
1. Login as any user
2. Click "Logout" in navigation
3. Expected: Redirected to home, session cleared
4. Try accessing /dashboard directly
5. Expected: Redirected to login page with warning

---

## 🤖 AI Engine Verification

### Blood Compatibility Rules Test

Test the AI compatibility in the code:

```python
from app import BloodCompatibilityAI

# Test case 1: O+ universal donor
compatible = BloodCompatibilityAI.get_compatible_blood_groups('O+')
# Expected: ['O+', 'O-']

# Test case 2: AB+ universal recipient
compatible = BloodCompatibilityAI.get_compatible_blood_groups('AB+')
# Expected: All 8 blood types

# Test case 3: Check specific compatibility
is_compat = BloodCompatibilityAI.is_compatible('O+', 'AB+')
# Expected: True (O+ can donate to AB+)

is_compat = BloodCompatibilityAI.is_compatible('B+', 'AB-')
# Expected: False (B+ cannot donate to AB-)
```

### Integration Test

The AI engine is automatically called when:
1. ✅ Displaying compatible requests on donor dashboard
2. ✅ Filtering donors on requestor dashboard
3. ✅ Validating donation acceptance
4. ✅ Showing "AI Recommended Compatible Donors" label

---

## 🔐 Security Features

### Password Hashing
- All passwords are hashed with SHA256
- Original passwords never stored
- Verified on login

### Session Management
- Flask sessions track logged-in users
- Session cleared on logout
- Login required for protected routes

### Input Validation
- Email format validation
- Blood group from predefined list only
- Password minimum length enforcement
- Unit numbers validated as positive integers

### Role-Based Access
- Donors cannot access requestor routes
- Requestors cannot create donations
- Unauthorized access redirected to login

---

## 📊 Data Storage (In-Memory)

All data stored during runtime in Python data structures:

### Users Dictionary
```python
users = {
    'john@donor.com': {
        'id': 'DONOR_ID_abc12345',
        'name': 'John Donor',
        'email': 'john@donor.com',
        'password_hash': 'sha256hash...',
        'blood_group': 'O+',
        'role': 'donor'
    }
}
```

### Requests List
```python
requests_list = [
    {
        'id': 'REQ_xyz78910',
        'blood_group': 'AB-',
        'units': 2,
        'requestor_email': 'jane@patient.com',
        'donor_email': None,  # or 'john@donor.com' after acceptance
        'status': 'Requested',  # or 'Confirmed'
        'timestamp': '2026-01-29 14:30:00'
    }
]
```

### Donation History Dictionary
```python
donation_history = {
    'john@donor.com': [
        {
            'request_id': 'REQ_xyz78910',
            'blood_group': 'AB-',
            'requestor_email': 'jane@patient.com',
            'date_time': '2026-01-29 15:45:00'
        }
    ]
}
```

---

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'flask'"
**Solution:**
```bash
# Ensure virtual environment is activated
pip install -r requirements.txt
```

### Issue: "Port 5000 already in use"
**Solution:**
Edit app.py and change the port:
```python
if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5001)
```

### Issue: Session data disappears on app restart
**Reason:** In-memory session storage is temporary
**Solution:** This is expected behavior. Use database for persistence in production.

### Issue: "Invalid blood group selected"
**Solution:** Only use valid blood groups: O+, O-, A+, A-, B+, B-, AB+, AB-

### Issue: Donor not seeing compatible requests
**Solution:**
1. Check blood group compatibility rules
2. Ensure request status is "Requested" (not already "Confirmed")
3. Verify blood groups match compatibility rules

### Issue: CSS not loading
**Solution:** Ensure `static/css/style.css` exists and Flask static folder is configured correctly

---

## 🔄 Application Workflow

### Complete Donor Workflow
1. Home (/) → Register Type → Register as Donor → Register Form
2. Login Type → Login as Donor → Enter Credentials
3. Dashboard displays compatible blood requests (AI-filtered)
4. Click "Accept Donation" on any compatible request
5. Confirm donation on confirmation page
6. Status changes from "Requested" to "ACCEPTED"
7. Donation added to donor history
8. View donation history on dashboard

### Complete Requestor Workflow
1. Home (/) → Register Type → Register as Requestor → Register Form
2. Login Type → Login as Requestor → Enter Credentials
3. Dashboard shows action buttons
4. Create Blood Request → Select blood group & units → Submit
5. Request appears in "My Requests" with status "Pending"
6. View Compatible Donors button shows AI-matched donors
7. When donor accepts → Status changes to "CONFIRMED"
8. View confirmed donations on dashboard

---

## 📈 Feature Verification Checklist

### Core Features
- ✅ User registration (Donor & Requestor)
- ✅ User login with role selection
- ✅ Unique ID generation (DONOR_ID, REQUESTOR_ID, REQ_ID)
- ✅ Flask sessions for authentication
- ✅ Password hashing (SHA256)
- ✅ Blood request creation
- ✅ Donation acceptance workflow
- ✅ Status lifecycle (Requested → Confirmed)

### Dashboard Features
- ✅ Donor dashboard (compatible requests, accepted donations, history)
- ✅ Requestor dashboard (my requests, compatible donors)
- ✅ Role-specific content rendering
- ✅ Request status updates

### AI Engine Features
- ✅ Blood compatibility rules implemented
- ✅ Automatic donor filtering by compatibility
- ✅ Compatible donor display with AI label
- ✅ Dynamic compatibility checks
- ✅ All 8 blood type combinations supported

### UI/UX Features
- ✅ Responsive design (mobile, tablet, desktop)
- ✅ Flash messages for all actions
- ✅ Navigation bar with logout
- ✅ Jinja2 template inheritance
- ✅ Professional styling with CSS
- ✅ Form validation messages

### Data Features
- ✅ In-memory user storage
- ✅ In-memory request storage
- ✅ In-memory donation history
- ✅ Persistent during runtime
- ✅ Session management

---

## 📝 Routes Summary

| Route | Method | Purpose | Auth Required |
|---|---|---|---|
| `/` | GET | Home page | No |
| `/register-type` | GET | Choose role | No |
| `/register/<type>` | GET,POST | Registration form | No |
| `/login-type` | GET | Choose role | No |
| `/login/<type>` | GET,POST | Login form | No |
| `/dashboard` | GET | User dashboard | Yes |
| `/request` | GET,POST | Create request | Yes (Requestor) |
| `/donors` | GET | View compatible donors | Yes (Requestor) |
| `/donor/<email>` | GET | Donor profile | Yes |
| `/donate-blood/<id>` | GET,POST | Accept donation | Yes (Donor) |
| `/confirm` | GET,POST | Confirm request | Yes (Requestor) |
| `/logout` | GET | Logout user | Yes |

---

## 🎓 Learning Points

### Blood Compatibility (Medical)
This application implements standard ABO and Rh blood group compatibility:

- **O Group**: Universal donor (O- is super universal)
- **AB Group**: Universal recipient (AB+ can receive all)
- **Rh Factor**: Negative blood safer for positive recipients
- **Compatibility**: Determined by antigen matching

### Flask Concepts
- Application initialization
- Route decorators
- Session management
- Template rendering with Jinja2
- Flash messages
- Form handling

### AI/Expert System
- Rule-based decision making
- Lookup tables for compatibility
- Automatic filtering logic
- Integration with business logic

### Security
- Password hashing
- Session protection
- Input validation
- Role-based access control

---

## 🚀 Next Steps

1. **Testing**: Follow test cases above
2. **Customization**: Modify colors, organization name, etc.
3. **Database Migration**: Replace in-memory storage with database
4. **Deployment**: Deploy to AWS, Heroku, or similar
5. **Features**: Add email notifications, SMS alerts, etc.

---

## 📞 Support

For issues or questions:
1. Check troubleshooting section
2. Review app.py comments
3. Check template syntax
4. Verify all files are present

---

**Application: BLOOD – Blood Bank Application**  
**Version: 1.0 - Milestone 1 (Local Development)**  
**Date: January 2026**  
**Status: ✅ Complete and Ready to Run**
