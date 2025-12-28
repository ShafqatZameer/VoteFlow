// Password strength indicator
document.addEventListener('DOMContentLoaded', function() {
    const password1 = document.querySelector('input[name="password1"]');
    const passwordStrength = document.getElementById('passwordStrength');
    
    if (password1 && passwordStrength) {
        password1.addEventListener('input', function() {
            const value = this.value;
            const strength = calculatePasswordStrength(value);
            
            if (value.length === 0) {
                passwordStrength.textContent = 'Strong';
                passwordStrength.style.color = '#48bb78';
            } else if (strength >= 4) {
                passwordStrength.textContent = 'Strong';
                passwordStrength.style.color = '#48bb78';
            } else if (strength >= 2) {
                passwordStrength.textContent = 'Medium';
                passwordStrength.style.color = '#ed8936';
            } else {
                passwordStrength.textContent = 'Weak';
                passwordStrength.style.color = '#f56565';
            }
        });
    }
});

function calculatePasswordStrength(password) {
    let strength = 0;
    
    // Length check
    if (password.length >= 8) strength++;
    if (password.length >= 12) strength++;
    
    // Contains lowercase
    if (/[a-z]/.test(password)) strength++;
    
    // Contains uppercase
    if (/[A-Z]/.test(password)) strength++;
    
    // Contains number
    if (/[0-9]/.test(password)) strength++;
    
    // Contains special character
    if (/[^A-Za-z0-9]/.test(password)) strength++;
    
    return strength;
}

// Form validation
const form = document.getElementById('registrationForm');
if (form) {
    form.addEventListener('submit', function(e) {
        const password1 = document.querySelector('input[name="password1"]').value;
        const password2 = document.querySelector('input[name="password2"]').value;
        
        if (password1 !== password2) {
            e.preventDefault();
            alert('Passwords do not match!');
        }
    });
}
