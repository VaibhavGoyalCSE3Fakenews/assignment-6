"""
Contact Management System
B.Tech CSE, SEC035 Web Programming Lab
Student Name: [Your Name]
Date: April 29, 2026
"""

from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# In-memory storage for contacts (list of dictionaries)
contacts = []

@app.route('/')
def index():
    """Display all contacts with search functionality"""
    search_query = request.args.get('search', '')
    
    # Filter contacts if search query exists
    if search_query:
        filtered_contacts = [
            contact for contact in contacts 
            if search_query.lower() in contact['name'].lower() or 
               search_query.lower() in contact['phone'].lower()
        ]
    else:
        filtered_contacts = contacts
    
    return render_template('index.html', contacts=filtered_contacts, search_query=search_query)

@app.route('/add', methods=['GET', 'POST'])
def add_contact():
    """Add new contact with validation"""
    if request.method == 'POST':
        name = request.form['name'].strip()
        phone = request.form['phone'].strip()
        email = request.form['email'].strip()
        
        # Input validation (Task 3 requirement)
        if not name or not phone or not email:
            flash('All fields are required!', 'error')
            return render_template('add_contact.html')
        
        # Add new contact
        new_contact = {
            'id': len(contacts) + 1,
            'name': name,
            'phone': phone,
            'email': email
        }
        contacts.append(new_contact)
        flash('Contact added successfully!', 'success')
        return redirect(url_for('index'))
    
    return render_template('add_contact.html')

@app.route('/edit/<int:contact_id>', methods=['GET', 'POST'])
def edit_contact(contact_id):
    """Edit existing contact (Task 5)"""
    contact = next((c for c in contacts if c['id'] == contact_id), None)
    
    if not contact:
        flash('Contact not found!', 'error')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        name = request.form['name'].strip()
        phone = request.form['phone'].strip()
        email = request.form['email'].strip()
        
        # Validation
        if not name or not phone or not email:
            flash('All fields are required!', 'error')
            return render_template('edit_contact.html', contact=contact)
        
        # Update contact
        contact['name'] = name
        contact['phone'] = phone
        contact['email'] = email
        flash('Contact updated successfully!', 'success')
        return redirect(url_for('index'))
    
    return render_template('edit_contact.html', contact=contact)

@app.route('/delete/<int:contact_id>')
def delete_contact(contact_id):
    """Delete contact (Task 6)"""
    global contacts
    contacts = [c for c in contacts if c['id'] != contact_id]
    flash('Contact deleted successfully!', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)