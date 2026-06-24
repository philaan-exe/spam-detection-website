# Spam Detection Website
 
 A small Django website for identifying spam messages using a lightweight spam classifier.
 
 ## Setup
 
 1. Create a virtual environment:
 
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```
 
 2. Install dependencies:
 
    ```bash
    pip install -r requirements.txt
    ```
 
 3. Run migrations:
 
    ```bash
    python manage.py migrate
    ```
 
 4. Start the development server:
 
    ```bash
    python manage.py runserver
    ```
 
 5. Open `http://127.0.0.1:8000/` in your browser.
 
 ## Usage
 
 Enter a message and click **Analyze** to see whether the site predicts it as spam or not.
