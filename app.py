from flask import Flask, redirect, request, render_template_string
import os

app = Flask(__name__)
application = app

DOMAINS = [
    'https://access.treatments.digital/productions.dhtml'
]

# Initialize counter
current_index = 0

@app.route('/')
def round_robin_balancer():
    global current_index
    
    # Try to get email from query parameter first (?pro=email@email.com)
    email = request.args.get('pro', '')
    
    # If no query parameter, serve a page that can handle the fragment
    if not email:
        return render_template_string('''
            <script>
                // Check if there's a fragment in the URL
                if (window.location.hash) {
                    var email = window.location.hash.substring(1); // Remove the '#'
                    // Redirect to the same URL with ?pro= parameter instead of #
                    window.location.href = '/?pro=' + encodeURIComponent(email);
                } else {
                    document.write('Invalid email');
                }
            </script>
        ''')
    
    # Basic email validation
    if not email or '@' not in email or '.' not in email:
        return "Invalid email.", 400
    
    # Get next domain in round-robin sequence
    target_domain = DOMAINS[current_index]
    
    # Increment index for next request
    current_index = (current_index + 1) % len(DOMAINS)
    
    # Construct target URL with the required ?pro= parameter format
    target_url = f"{target_domain}?pro={email}"
    
    # Instant redirect
    return redirect(target_url, code=302)

if __name__ == '__main__':
    app.run(debug=True)