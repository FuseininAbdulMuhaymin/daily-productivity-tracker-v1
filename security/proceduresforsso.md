1	User clicks Continue with Google.
2	Your backend creates an authorization URL and state value.
3	Browser redirects the user to Google.
4	User enters credentials on Google's website.
5	Google authenticates the user.
6	Google redirects the browser to your callback with an authorization code and state.
7	Your backend validates the state and exchanges the code for tokens.
8	Your backend validates the user's identity using Google's OIDC information.
9	Your backend checks whether the user exists in PostgreSQL.
10	Your backend creates a user or retrieves the existing user.
11	Your backend creates its own JWT or session.
12	The user can access protected resources in your application.