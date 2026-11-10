# dependencies.py# Handles JWT generation, passwords, and tokens
#oauth.py # Handles communicating with Google/GitHub APIs


Step 2: Set Up Google Console Credentials
1.Before writing code, you need keys from Google:

2.Go to the Google Cloud Console.

3.Create a new project and set up an OAuth 2.0 Client ID (choose Web Application).

4.Set your Authorized Redirect URI to: http://localhost:8000/auth/google/callback.

NB:Copy your Client ID and Client Secre