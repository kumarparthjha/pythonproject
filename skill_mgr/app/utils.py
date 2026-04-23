import requests

class Location:
    """Class to represent a geographic location."""
    def __init__(self, city='Unknown', state='Unknown', country='Unknown'):
        self.city = city
        self.state = state
        self.country = country

    def to_dict(self):
        return {
            'city': self.city,
            'state': self.state,
            'country': self.country
        }
    
    def __str__(self):
        return f"{self.city}, {self.state}, {self.country}"

def get_location_from_ip(ip_address):
    """
    Fetches location from IP address and returns a Location object.
    Demonstrates using classes for data structuring.
    """
    try:
        if ip_address in ['127.0.0.1', 'localhost']:
            response = requests.get('https://ipapi.co/json/')
        else:
            response = requests.get(f'https://ipapi.co/{ip_address}/json/')
            
        if response.status_code == 200:
            data = response.json()
            return Location(
                city=data.get('city', 'Unknown'),
                state=data.get('region', 'Unknown'),
                country=data.get('country_name', 'Unknown')
            )
    except Exception as e:
        print(f"Error fetching location: {e}")
        
from functools import wraps
from flask import flash, redirect, url_for
from flask_login import current_user

def roles_required(*roles):
    """
    Custom decorator for role-based access control.
    Demonstrates: Closures, Decorators, and *args.
    """
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                return redirect(url_for('auth.login'))
            if current_user.role not in roles:
                flash(f"Access denied. Required roles: {', '.join(roles)}", "danger")
                return redirect(url_for('auth.index'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator
