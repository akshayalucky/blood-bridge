# BLOOD – Blood Bank Application
## Milestone 1 – Local Development

A complete Flask web application for managing blood donations and requests with AI-powered blood compatibility matching.

---

## Project Overview

**BLOOD** is a blood bank management system designed to connect blood donors with those in need of blood transfusions. The application uses an expert system (Blood Compatibility AI Engine) to intelligently match donors with requestors based on medical blood compatibility rules.

### Key Features

#### Core Functionality
- **User Registration & Login**: Secure user authentication with two roles (Donor & Requestor)
- **Role-Based Access**: Different dashboards and features for donors and requestors
- **Blood Request Management**: Requestors can create and track blood requests
- **Donation Workflow**: Donors can accept requests and track donation history
- **Status Tracking**: Real-time request status updates (Requested → Confirmed)

#### AI Features
- **Blood Compatibility AI Engine**: Rule-based expert system for determining compatible blood groups
- **Smart Donor Filtering**: Automatically filters donors by medical compatibility
- **Dynamic Compatibility Matching**: Updates in real-time based on blood groups
- **Medical Standards Compliance**: Uses standard transfusion compatibility rules

#### Data Management
- **In-Memory Storage**: Dictionaries and lists for fast, local development
- **Unique ID Generation**: UUID-based IDs for donors (donor_id), requestors (requestor_id), and requests (request_id)
- **Donation History**: Persistent tracking of all donations during runtime
- **Session Management**: Flask sessions for secure authentication

---

## Folder Structure

```
BLOODBANK/
│
├── app.py                          # Main Flask application with AI engine
├── requirements.txt                # Python dependencies
├── README.md                       # This file
│
├── templates/                      # Jinja2 HTML templates
│   ├── index.html                 # Home page
│   ├── register_type.html         # Registration role selection
│   ├── register.html              # Registration form
│   ├── login_type.html            # Login role selection
│   ├── login.html                 # Login form
│   ├── dashboard.html             # User dashboard (role-specific)
│   ├── request.html               # Create blood request form
│   ├── donors.html                # View compatible donors
│   ├── donor_profile.html         # Donor profile and history
│   └── confirmation.html          # Donation confirmation
│
└── static/                         # Static files
    └── css/
        └── style.css              # Application styling
```

---

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Download Project
```bash
cd c:\PROJECT\Blood Bridge Project\BLOODBANK
```

### Step 2: Create Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python app.py
```

### Step 5: Access the Application
Open your web browser and navigate to:
```
http://127.0.0.1:5000
```

---

## How to Use

### Donor Flow
1. **Register as Donor**
   - Go to Home → Register → Select "Donor"
   - Enter name, email, password, and blood group
   - Click "Register"

2. **Login as Donor**
   - Go to Home → Login → Select "Donor"
   - Enter email and password

3. **View Compatible Requests**
   - Dashboard shows all active blood requests compatible with your blood group
   - AI Engine automatically filters requests based on blood compatibility rules

4. **Accept a Donation**
   - Click "Accept Donation" on any compatible request
   - Confirm your donation
   - Status updates to "ACCEPTED"

5. **View Donation History**
   - Dashboard displays all completed donations
   - Shows blood group, requestor email, and donation date/time

### Requestor Flow
1. **Register as Requestor**
   - Go to Home → Register → Select "Requestor"
   - Enter name, email, password, and blood group
   - Click "Register"

2. **Login as Requestor**
   - Go to Home → Login → Select "Requestor"
   - Enter email and password

3. **Create Blood Request**
   - Click "Create Request" on dashboard
   - Select blood group and units needed
   - Submit request

4. **Track Request Status**
   - Dashboard shows all your requests
   - Status updates when a donor accepts: "CONFIRMED"
   - View AI-recommended compatible donors

5. **View Donor Profiles**
   - Click "View Compatible Donors"
   - See donors filtered by AI compatibility
   - View donor profiles and donation history

---

## Blood Compatibility AI Engine

### Overview
The Blood Compatibility AI Engine is a rule-based expert system that determines medically compatible blood groups using standard transfusion rules.

### Compatibility Rules

| Requested Blood | Compatible Donor Groups |
|---|---|
| O+ | O+, O- |
| O- | O- |
| A+ | A+, A-, O+, O- |
| A- | A-, O- |
| B+ | B+, B-, O+, O- |
| B- | B-, O- |
| AB+ | All (AB+, AB-, A+, A-, B+, B-, O+, O-) |
| AB- | AB-, A-, B-, O- |

### AI Features
- **Automatic Filtering**: Donors are automatically filtered based on blood compatibility
- **Dynamic Updates**: Compatibility rules apply in real-time
- **Universal Donors**: O- and O+ donors can donate to most recipients
- **Universal Recipients**: AB+ and AB- recipients can receive from all groups
- **Rh Factor Consideration**: Negative blood can donate to both positive and negative recipients

### Integration Points
- **Donor Dashboard**: Shows only compatible blood requests
- **Requestor Dashboard**: Shows AI-recommended compatible donors
- **Donor Filtering**: Automatically filters by compatibility when accepting donations

---

## Data Storage Structure

### Users Dictionary
```python
users = {
    'email@example.com': {
        'id': 'DONOR_ID_abc12345',      # or REQUESTOR_ID_xxx
        'name': 'John Doe',
        'email': 'email@example.com',
        'password_hash': 'hashed_password',
        'blood_group': 'O+',
        'role': 'donor'                  # or 'requestor'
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
        'requestor_email': 'requestor@example.com',
        'donor_email': None,             # or 'donor@example.com' when accepted
        'status': 'Requested',           # or 'Confirmed'
        'timestamp': '2026-01-29 14:30:00'
    }
]
```

### Donation History Dictionary
```python
donation_history = {
    'donor@example.com': [
        {
            'request_id': 'REQ_xyz78910',
            'blood_group': 'AB-',
            'requestor_email': 'requestor@example.com',
            'date_time': '2026-01-29 15:45:00'
        }
    ]
}
```

---

## API Routes

| Route | Method | Description | Authentication |
|---|---|---|---|
| `/` | GET | Home page | None |
| `/register-type` | GET | Registration role selection | None |
| `/register/<user_type>` | GET, POST | User registration | None |
| `/login-type` | GET | Login role selection | None |
| `/login/<user_type>` | GET, POST | User login | None |
| `/dashboard` | GET | User dashboard | Required |
| `/request` | GET, POST | Create blood request | Required (Requestor) |
| `/donate-blood/<request_id>` | GET, POST | Accept donation | Required (Donor) |
| `/donors` | GET | View compatible donors | Required (Requestor) |
| `/donor/<donor_email>` | GET | Donor profile | Required |
| `/confirm` | GET, POST | Confirm request | Required (Requestor) |
| `/logout` | GET | Logout user | Required |

---

## Technology Stack

### Backend
- **Flask 2.3.3**: Python web framework
- **Werkzeug 2.3.7**: WSGI utilities and security
- **Python 3.8+**: Core language

### Frontend
- **Jinja2**: Template engine (included with Flask)
- **HTML5**: Markup
- **CSS3**: Styling
- **Bootstrap**: (Optional, for enhanced UI)

### Features
- **UUID**: Unique ID generation
- **SHA256**: Password hashing
- **Flask Sessions**: User authentication and state management
- **Flash Messages**: User feedback and notifications

---

## Security Features

1. **Password Hashing**: SHA256 encryption for all passwords
2. **Session Management**: Flask sessions prevent unauthorized access
3. **Login Required Decorator**: Protects routes requiring authentication
4. **Role-Based Access Control**: Ensures donors and requestors see appropriate features
5. **Input Validation**: All form inputs are validated server-side

---

## Future Enhancements

### Cloud Infrastructure
- **AWS Integration**: Deploy on EC2 or Lambda
- **AWS RDS**: Replace in-memory storage with relational database
- **DynamoDB**: NoSQL database alternative for scalability
- **boto3**: AWS SDK for Python integration

### Advanced Features
- **Email Notifications**: Automatic email alerts for request updates
- **SMS Alerts**: SMS notifications for urgent requests
- **Geolocation**: Show nearby donors/hospitals
- **Blood Inventory Tracking**: Real-time blood bank inventory
- **Analytics Dashboard**: Statistics on donations and requests
- **Advanced AI**: Machine learning for demand prediction
- **Mobile App**: React Native or Flutter application

### Data & Reporting
- **PostgreSQL/MySQL**: Persistent database storage
- **MongoDB**: Document-based storage option
- **Redis**: Caching and session management
- **Reporting Engine**: Generate donation and request reports
- **Data Exports**: CSV/PDF export functionality

### User Experience
- **Email Verification**: Two-factor authentication
- **Profile Management**: User profile editing and settings
- **Search & Filter**: Advanced search functionality
- **Maps Integration**: Show blood banks and hospitals
- **Dark Mode**: Application theme options

### DevOps & Deployment
- **Docker**: Containerization
- **Kubernetes**: Orchestration
- **CI/CD Pipeline**: Automated testing and deployment
- **Monitoring**: Application health monitoring
- **Logging**: Centralized logging system

---

## Running in Production

For production deployment, make the following changes:

```python
# In app.py
app.secret_key = 'generate-strong-random-secret-key-here'
app.run(debug=False)  # Disable debug mode
```

Additional recommendations:
- Use a production WSGI server (Gunicorn, uWSGI)
- Implement proper database (PostgreSQL, MySQL, DynamoDB)
- Use environment variables for configuration
- Implement proper logging
- Set up HTTPS/SSL certificates
- Use a reverse proxy (Nginx, Apache)

---

## Troubleshooting

### Issue: Port 5000 already in use
**Solution**: Change port in app.py
```python
app.run(port=5001)
```

### Issue: Module not found error
**Solution**: Ensure virtual environment is activated and requirements installed
```bash
pip install -r requirements.txt
```

### Issue: Session data lost
**Solution**: This is expected in development. Session data clears when app restarts.

### Issue: Password/Login not working
**Solution**: Ensure passwords match during registration and credentials are correct during login.

---

## Author & License

**Project**: BLOOD – Blood Bank Application  
**Version**: 1.0 (Milestone 1 - Local Development)  
**Created**: January 2026  
**License**: MIT

---

## Support & Contributing

For questions, issues, or feature requests, please contact the development team.

---

## Disclaimer

This application is designed for educational and demonstration purposes. For a real blood bank system, consult with medical professionals and follow regulatory compliance guidelines (FDA, AABB, etc.).

---

**Enjoy using BLOOD – Blood Bank Application!**
