// Assume we have a function to check if the user is logged in
function isLoggedIn() {
  return localStorage.getItem('isLoggedIn') === 'true';
}

// Assume we have a function to get the user role
function getUserRole() {
  return localStorage.getItem('role');
}

// Assume we have a function to check if the user is an admin
function isAdmin() {
  return getUserRole() === 'admin';
}

// This is the main function to redirect the user
function redirectUser() {
  if (!isLoggedIn()) {
    // Redirect to login page if not logged in
    window.location.href = '/login';
  } else if (isAdmin()) {
    // Redirect to admin page if admin
    window.location.href = '/admin';
  } else {
    // Redirect to user page if logged in but not admin
    window.location.href = '/user';
  }
}

// Call the redirectUser function when the page loads
window.onload = redirectUser;

// You can also call the redirectUser function on each page load
// if you're using a framework or library like React or Angular
// for example, you can use the useEffect hook in React
// Using React with hooks
import { useEffect } from 'react';

function App() {
  useEffect(() => {
    redirectUser();
  }, []);

  return <div>Content</div>;
}
// Using React with class components
import React, { Component } from 'react';

class App extends Component {
  componentDidMount() {
    this.redirectUser();
  }

  redirectUser = () => {
    if (!isLoggedIn()) {
      window.location.href = '/login';
    } else if (isAdmin()) {
      window.location.href = '/admin';
    } else {
      window.location.href = '/user';
    }
  };

  render() {
    return <div>Content</div>;
  }
}
// Using Angular
import { Component } from '@angular/core';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css']
})
export class AppComponent {
  ngOnInit() {
    this.redirectUser();
  }

  redirectUser() {
    if (!isLoggedIn()) {
      window.location.href = '/login';
    } else if (isAdmin()) {
      window.location.href = '/admin';
    } else {
      window.location.href = '/user';
    }
  }
}
