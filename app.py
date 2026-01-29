"""
BLOOD – Blood Bank Application
Milestone 1 - Local Development

A Flask web application for managing blood donations and requests.
Features: User registration/login, blood requests, donation tracking, and AI-powered blood compatibility.
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash
from datetime import datetime
import uuid
import hashlib
from functools import wraps

# ============================================================================
# BLOOD COMPATIBILITY AI ENGINE (Rule-Based Expert System)
# ============================================================================

class BloodCompatibilityAI:
    """
    Blood Compatibility AI Engine - Rule-based expert system for determining
    medically compatible blood groups based on standard transfusion rules.
    """
    
    # Blood compatibility rules mapping
    # Key: requested blood group, Value: list of compatible donor blood groups
    COMPATIBILITY_RULES = {
        'O+': ['O+', 'O-'],                          # O+ universal donor
        'O-': ['O-'],                                # O- universal donor (rare)
        'A+': ['A+', 'A-', 'O+', 'O-'],            # A+ can receive from A, O groups
        'A-': ['A-', 'O-'],                         # A- can receive from A-, O-
        'B+': ['B+', 'B-', 'O+', 'O-'],            # B+ can receive from B, O groups
        'B-': ['B-', 'O-'],                         # B- can receive from B-, O-
        'AB+': ['AB+', 'AB-', 'A+', 'A-', 'B+', 'B-', 'O+', 'O-'],  # AB+ universal recipient
        'AB-': ['AB-', 'A-', 'B-', 'O-'],          # AB- can receive from all negative
    }
    
    @staticmethod
    def get_compatible_blood_groups(requested_blood_group):
        """
        Determines compatible donor blood groups for a requested blood group.
        
        Args:
            requested_blood_group (str): The blood group of the requestor (e.g., 'O+', 'AB-')
        
        Returns:
            list: List of compatible donor blood groups, or empty list if invalid group
            
        Medical Rules Applied:
        - Rh factor: negative blood can donate to both negative and positive
        - ABO system: O group is universal donor, AB is universal recipient
        - Antigen compatibility ensures safe transfusions
        """
        return BloodCompatibilityAI.COMPATIBILITY_RULES.get(requested_blood_group, [])
    
    @staticmethod
    def is_compatible(donor_blood_group, requested_blood_group):
        """
        Check if a donor's blood group is compatible with a request.
        
        Args:
            donor_blood_group (str): Donor's blood group
            requested_blood_group (str): Requestor's blood group
        
        Returns:
            bool: True if compatible, False otherwise
        """
        compatible_groups = BloodCompatibilityAI.get_compatible_blood_groups(requested_blood_group)
        return donor_blood_group in compatible_groups


# ============================================================================
# FLASK APP INITIALIZATION
# ============================================================================

app = Flask(__name__)
app.secret_key = 'blood-bank-secret-key-2026'  # Change in production
app.config['SESSION_TYPE'] = 'filesystem'

# ============================================================================
# IN-MEMORY DATA STORAGE
# ============================================================================

# Users storage: {email: {id, name, email, password_hash, blood_group, role}}
users = {}

# Blood requests storage: list of request dictionaries
requests_list = []

# Donation history: {donor_email: [{request_id, blood_group, requestor_email, date_time}]}
donation_history = {}

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def hash_password(password):
    """Hash password using SHA256."""
    return hashlib.sha256(password.encode()).hexdigest()

def generate_unique_id(prefix):
    """Generate unique ID with prefix."""
    return f"{prefix}_{uuid.uuid4().hex[:8]}"

def login_required(f):
    """Decorator to require login for a route."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_email' not in session:
            flash('Please log in first.', 'warning')
            return redirect(url_for('login_type'))
        return f(*args, **kwargs)
    return decorated_function

def get_user_by_email(email):
    """Retrieve user by email."""
    return users.get(email)

def get_request_by_id(request_id):
    """Retrieve blood request by ID."""
    for req in requests_list:
        if req['id'] == request_id:
            return req
    return None

# ============================================================================
# ROUTES
# ============================================================================

@app.route('/')
def index():
    """Home page - displays application overview."""
    return render_template('index.html')

@app.route('/register-type')
def register_type():
    """Show registration type selection (Donor or Requestor)."""
    return render_template('register_type.html')

@app.route('/register/<user_type>', methods=['GET', 'POST'])
def register(user_type):
    """Handle user registration."""
    if user_type not in ['donor', 'requestor']:
        flash('Invalid user type.', 'danger')
        return redirect(url_for('register_type'))
    
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()
        confirm_password = request.form.get('confirm_password', '').strip()
        blood_group = request.form.get('blood_group', '').strip()
        
        # Validation
        if not all([name, email, password, confirm_password, blood_group]):
            flash('All fields are required.', 'danger')
            return render_template('register.html', user_type=user_type)
        
        if password != confirm_password:
            flash('Passwords do not match.', 'danger')
            return render_template('register.html', user_type=user_type)
        
        if len(password) < 6:
            flash('Password must be at least 6 characters.', 'danger')
            return render_template('register.html', user_type=user_type)
        
        if email in users:
            flash('Email already registered.', 'danger')
            return render_template('register.html', user_type=user_type)
        
        # Valid blood groups
        valid_blood_groups = ['O+', 'O-', 'A+', 'A-', 'B+', 'B-', 'AB+', 'AB-']
        if blood_group not in valid_blood_groups:
            flash('Invalid blood group selected.', 'danger')
            return render_template('register.html', user_type=user_type)
        
        # Create new user
        user_id = generate_unique_id(f'{user_type.upper()}_ID')
        users[email] = {
            'id': user_id,
            'name': name,
            'email': email,
            'password_hash': hash_password(password),
            'blood_group': blood_group,
            'role': user_type
        }
        
        # Initialize donation history for donors
        if user_type == 'donor':
            donation_history[email] = []
        
        flash(f'Registration successful! Please log in.', 'success')
        return redirect(url_for('login_type'))
    
    return render_template('register.html', user_type=user_type)

@app.route('/login-type')
def login_type():
    """Show login type selection (Donor or Requestor)."""
    return render_template('login_type.html')

@app.route('/login/<user_type>', methods=['GET', 'POST'])
def login(user_type):
    """Handle user login."""
    if user_type not in ['donor', 'requestor']:
        flash('Invalid user type.', 'danger')
        return redirect(url_for('login_type'))
    
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()
        
        if not email or not password:
            flash('Email and password are required.', 'danger')
            return render_template('login.html', user_type=user_type)
        
        user = get_user_by_email(email)
        if not user or user['role'] != user_type:
            flash('Invalid credentials or user type mismatch.', 'danger')
            return render_template('login.html', user_type=user_type)
        
        if user['password_hash'] != hash_password(password):
            flash('Invalid credentials.', 'danger')
            return render_template('login.html', user_type=user_type)
        
        # Set session
        session['user_email'] = email
        session['user_role'] = user_type
        session['user_name'] = user['name']
        session['user_blood_group'] = user['blood_group']
        
        flash(f'Welcome, {user["name"]}!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('login.html', user_type=user_type)

@app.route('/dashboard')
@login_required
def dashboard():
    """Display dashboard based on user role."""
    user_email = session.get('user_email')
    user_role = session.get('user_role')
    user = get_user_by_email(user_email)
    
    if user_role == 'donor':
        # Donor dashboard: show active requests with compatible blood groups
        compatible_requests = []
        for req in requests_list:
            if req['status'] == 'Requested':
                # AI Engine: Check blood compatibility
                if BloodCompatibilityAI.is_compatible(user['blood_group'], req['blood_group']):
                    compatible_requests.append(req)
        
        # Donor's accepted donations
        donated = [req for req in requests_list if req['donor_email'] == user_email and req['status'] == 'Confirmed']
        
        return render_template('dashboard.html',
                             user_role='donor',
                             compatible_requests=compatible_requests,
                             donated=donated,
                             donation_history=donation_history.get(user_email, []))
    
    else:  # requestor
        # Requestor dashboard: show own requests
        my_requests = [req for req in requests_list if req['requestor_email'] == user_email]
        
        # Get AI-compatible donors for each request
        compatible_donors_map = {}
        for req in my_requests:
            compatible_blood_groups = BloodCompatibilityAI.get_compatible_blood_groups(req['blood_group'])
            compatible_donors = [u for u in users.values()
                               if u['role'] == 'donor' and u['blood_group'] in compatible_blood_groups]
            compatible_donors_map[req['id']] = compatible_donors
        
        return render_template('dashboard.html',
                             user_role='requestor',
                             my_requests=my_requests,
                             compatible_donors_map=compatible_donors_map)

@app.route('/request', methods=['GET', 'POST'])
@login_required
def create_request():
    """Create a new blood request (for requestors only)."""
    user_email = session.get('user_email')
    user_role = session.get('user_role')
    
    if user_role != 'requestor':
        flash('Only requestors can create blood requests.', 'danger')
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        blood_group = request.form.get('blood_group', '').strip()
        units = request.form.get('units', '').strip()
        
        if not blood_group or not units:
            flash('All fields are required.', 'danger')
            return render_template('request.html')
        
        try:
            units = int(units)
            if units <= 0:
                raise ValueError
        except ValueError:
            flash('Units must be a positive number.', 'danger')
            return render_template('request.html')
        
        valid_blood_groups = ['O+', 'O-', 'A+', 'A-', 'B+', 'B-', 'AB+', 'AB-']
        if blood_group not in valid_blood_groups:
            flash('Invalid blood group selected.', 'danger')
            return render_template('request.html')
        
        # Create new request
        new_request = {
            'id': generate_unique_id('REQ'),
            'blood_group': blood_group,
            'units': units,
            'requestor_email': user_email,
            'donor_email': None,
            'status': 'Requested',
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        requests_list.append(new_request)
        flash('Blood request created successfully!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('request.html')

@app.route('/donors')
@login_required
def view_donors():
    """View all compatible donors (for requestors)."""
    user_email = session.get('user_email')
    user_role = session.get('user_role')
    user = get_user_by_email(user_email)
    
    if user_role != 'requestor':
        flash('Only requestors can view donors.', 'danger')
        return redirect(url_for('dashboard'))
    
    # AI Engine: Get compatible donors based on requestor's blood group
    compatible_blood_groups = BloodCompatibilityAI.get_compatible_blood_groups(user['blood_group'])
    compatible_donors = [u for u in users.values()
                        if u['role'] == 'donor' and u['blood_group'] in compatible_blood_groups]
    
    return render_template('donors.html',
                         compatible_donors=compatible_donors,
                         ai_label='AI Recommended Compatible Donors')

@app.route('/donor/<donor_email>')
@login_required
def donor_profile(donor_email):
    """View donor profile and donation history."""
    donor = get_user_by_email(donor_email)
    
    if not donor or donor['role'] != 'donor':
        flash('Donor not found.', 'danger')
        return redirect(url_for('dashboard'))
    
    history = donation_history.get(donor_email, [])
    return render_template('donor_profile.html', donor=donor, history=history)

@app.route('/donate-blood/<request_id>', methods=['GET', 'POST'])
@login_required
def accept_donation(request_id):
    """Accept a blood donation request (for donors)."""
    user_email = session.get('user_email')
    user_role = session.get('user_role')
    
    if user_role != 'donor':
        flash('Only donors can accept donations.', 'danger')
        return redirect(url_for('dashboard'))
    
    blood_request = get_request_by_id(request_id)
    if not blood_request:
        flash('Request not found.', 'danger')
        return redirect(url_for('dashboard'))
    
    if blood_request['status'] != 'Requested':
        flash('This request has already been handled.', 'danger')
        return redirect(url_for('dashboard'))
    
    # Check AI compatibility
    donor = get_user_by_email(user_email)
    if not BloodCompatibilityAI.is_compatible(donor['blood_group'], blood_request['blood_group']):
        flash('Your blood group is not compatible with this request.', 'danger')
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        # Update request status
        blood_request['donor_email'] = user_email
        blood_request['status'] = 'Confirmed'
        
        # Add to donation history
        donation_entry = {
            'request_id': request_id,
            'blood_group': blood_request['blood_group'],
            'requestor_email': blood_request['requestor_email'],
            'date_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        if user_email not in donation_history:
            donation_history[user_email] = []
        donation_history[user_email].append(donation_entry)
        
        flash('Blood donation accepted successfully!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('confirmation.html', request=blood_request)

@app.route('/confirm', methods=['GET', 'POST'])
@login_required
def confirm_request():
    """Confirm a blood request (for requestors)."""
    if request.method == 'POST':
        request_id = request.form.get('request_id', '').strip()
        blood_request = get_request_by_id(request_id)
        
        if not blood_request:
            flash('Request not found.', 'danger')
            return redirect(url_for('dashboard'))
        
        if blood_request['requestor_email'] != session.get('user_email'):
            flash('You do not have permission to confirm this request.', 'danger')
            return redirect(url_for('dashboard'))
        
        if blood_request['status'] != 'Confirmed':
            flash('Request status must be confirmed by a donor first.', 'danger')
            return redirect(url_for('dashboard'))
        
        flash('Request confirmed!', 'success')
        return redirect(url_for('dashboard'))
    
    return redirect(url_for('dashboard'))

@app.route('/logout')
def logout():
    """Logout user and clear session."""
    session.clear()
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('index'))

# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors."""
    return render_template('index.html'), 404

@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors."""
    flash('An internal error occurred. Please try again.', 'danger')
    return redirect(url_for('index')), 500

# ============================================================================
# APP ENTRY POINT
# ============================================================================

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
