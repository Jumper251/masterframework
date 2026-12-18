from flask import redirect, url_for, session

# Assuming 'is_logged_in' and 'is_admin' are boolean values indicating the user's status
is_logged_in = session.get('logged_in', False)
is_admin = session.get('admin', False)

if not is_logged_in:
    return redirect(url_for('login'))
elif is_admin:
    return redirect(url_for('admin_page'))
else:
    return redirect(url_for('user_page'))
