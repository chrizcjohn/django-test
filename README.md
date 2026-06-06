# Django Test Project

This is a simple Django web application designed to demonstrate dynamic pages, API endpoints, and database interactions.

## Project Structure

Here is how the project is organized:
* **`config/`**: The main configuration folder for the Django project. It contains settings (`settings.py`) and root URL routing (`urls.py`).
* **`pages/`**: A Django application that handles the website logic.
  * **`models.py`**: Defines the database structures (like `SecurityLog`).
  * **`views.py`**: Contains the Python functions that process web requests and return responses or HTML pages.
  * **`urls.py`**: Maps specific web addresses (URLs) to their corresponding views.
  * **`templates/pages/`**: Contains the HTML files that define the visual layout of the website.
* **`db.sqlite3`**: A lightweight SQLite database used to store project data.
* **`manage.py`**: A command-line utility that lets you interact with this Django project (e.g., start the server, make migrations).

---

## Features & Pages

Here are the specific web pages and endpoints built into this project:

### 1. User Interface Pages
* **Homepage (`/`)**: Renders the `home.html` template.
* **Rapid Dev (`/rapid-dev/`)**: Renders the `rapid_dev.html` template for development/testing utilities.
* **Security Center (`/secure/`)**: Renders the `secure.html` template. It displays a list of security logs retrieved from the database.

### 2. Database Logs
* **Security Log Creator (`/secure/add/`)**: A backend endpoint that accepts `POST` requests to save new security events (title and severity) into the database, then redirects back to the Security Center page.

### 3. Basic Test Pages & APIs
* **Hello World (`/testpage/`)**: A simple text response displaying "hello world".
* **Greet User (`/greet/?name=YourName`)**: Reads a name parameter from the web address and returns a personalized greeting (defaults to "Hello, Guest!").
* **Static API Submission (`/submit/`)**: Accepts `POST` requests and responds with JSON data confirming the message received.
* **Dynamic API Submission (`/submit/<item_id>/`)**: Accepts `POST` requests for a specific item ID and performs simulated actions, returning JSON confirmation.
