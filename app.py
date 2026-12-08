# Task Management Application
# Developed by TrackLuupO

from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3

app = Flask(__name__)
app.secret_key = 'your_secret_key' # Required for flash messages

# Helper function to connect to the database
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# View all tasks & Filter tasks by status
@app.route('/')
def index():
    status_filter = request.args.get('status', 'All')
    conn = get_db_connection()
    
    if status_filter == 'All':
        tasks = conn.execute('SELECT * FROM tasks').fetchall()
    else:
        tasks = conn.execute('SELECT * FROM tasks WHERE status = ?', (status_filter,)).fetchall()
        
    conn.close()
    return render_template('index.html', tasks=tasks, current_filter=status_filter)

# 1. Create a new task
@app.route('/add', methods=('POST',))
def add():
    title = request.form['title']
    description = request.form['description']
    
    # Input validation
    if not title or not description:
        flash('Title and Description are required!', 'danger')
    else:
        conn = get_db_connection()
        conn.execute('INSERT INTO tasks (title, description) VALUES (?, ?)', (title, description))
        conn.commit()
        conn.close()
        flash('Task added successfully!', 'success')
        
    return redirect(url_for('index'))

# 3. Edit an existing task
@app.route('/edit/<int:id>', methods=('GET', 'POST'))
def edit(id):
    conn = get_db_connection()
    task = conn.execute('SELECT * FROM tasks WHERE id = ?', (id,)).fetchone()
    
    if task is None:
        flash('Task not found!', 'danger')
        return redirect(url_for('index'))

    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        
        if not title or not description:
            flash('Title and Description are required!', 'danger')
        else:
            conn.execute('UPDATE tasks SET title = ?, description = ? WHERE id = ?', (title, description, id))
            conn.commit()
            conn.close()
            flash('Task updated successfully!', 'success')
            return redirect(url_for('index'))
            
    return render_template('edit.html', task=task)

# 4. Delete a task
@app.route('/delete/<int:id>', methods=('POST',))
def delete(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM tasks WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Task deleted!', 'info')
    return redirect(url_for('index'))

# 5. Change task status between Pending and Completed
@app.route('/toggle/<int:id>', methods=('POST',))
def toggle(id):
    conn = get_db_connection()
    task = conn.execute('SELECT status FROM tasks WHERE id = ?', (id,)).fetchone()
    
    if task:
        new_status = 'Completed' if task['status'] == 'Pending' else 'Pending'
        conn.execute('UPDATE tasks SET status = ? WHERE id = ?', (new_status, id))
        conn.commit()
        
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
