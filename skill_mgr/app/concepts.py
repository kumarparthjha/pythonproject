import os
import json
from datetime import datetime
from abc import ABC, abstractmethod

# --- BASIC CONCEPTS ---

# 1. Variables and Data Types
app_name = "Skill Management System"
version = 1.0
is_active = True
supported_formats = ['pdf', 'jpg', 'png'] # List
config = {"theme": "dark", "timeout": 30} # Dictionary

# 2. List Comprehensions (Intermediate)
# Example: Getting uppercase versions of supported formats
upper_formats = [fmt.upper() for fmt in supported_formats]

# --- INTERMEDIATE CONCEPTS: CLASSES AND OOP ---

# 3. Base Class (Abstraction)
class Document(ABC):
    def __init__(self, filename, owner):
        self.filename = filename
        self.owner = owner
        self.timestamp = datetime.now()

    @abstractmethod
    def get_details(self):
        pass

# 4. Inheritance
class CertificationDocument(Document):
    def __init__(self, filename, owner, skill_name):
        super().__init__(filename, owner)
        self.skill_name = skill_name
        self.status = "Pending"

    # Polymorphism: Implementing abstract method
    def get_details(self):
        return f"Cert: {self.skill_name} for {self.owner} ({self.status})"

# --- ADVANCED CONCEPTS: DECORATORS AND CONTEXT MANAGERS ---

# 5. Custom Decorator
def log_action(func):
    def wrapper(*args, **kwargs):
        print(f"[LOG] Executing {func.__name__} at {datetime.now()}")
        result = func(*args, **kwargs)
        print(f"[LOG] Finished {func.__name__}")
        return result
    return wrapper

@log_action
def process_upload(file_data):
    # Simulated processing
    return f"Processed {len(file_data)} bytes"

# 6. Context Manager (Intermediate)
class TempFileHandler:
    def __init__(self, filepath):
        self.filepath = filepath

    def __enter__(self):
        print(f"Opening {self.filepath}")
        # In a real app, this might open a file or connection
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Closing {self.filepath}")
        if exc_type:
            print(f"An error occurred: {exc_val}")
        return True # Suppress exceptions for demo

# --- LIBRARIES ---

# 7. Using 'json' library
def export_to_json(data, filepath):
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=4)

# 8. Using 'os' library
def list_uploads(directory):
    if os.path.exists(directory):
        return os.listdir(directory)
    return []

if __name__ == "__main__":
    # Demonstration
    cert = CertificationDocument("cert.pdf", "John Doe", "Python")
    print(cert.get_details())
    
    print(process_upload(b"some data"))
    
    with TempFileHandler("test.txt") as handler:
        print("Working inside context manager")
