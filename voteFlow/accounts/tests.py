from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from .forms import RegistrationForm

User = get_user_model()


class UserRegistrationTests(TestCase):
    """Test cases for user registration functionality"""
    
    def setUp(self):
        """Set up test client and test data"""
        self.client = Client()
        self.register_url = reverse('accounts:register')
        self.valid_user_data = {
            'full_name': 'Test User',
            'email': 'testuser@example.com',
            'city': 'Karachi',
            'na_no': 'NA-250',
            'phone_number': '03001234567',
            'password1': 'TestPass123!',
            'password2': 'TestPass123!',
        }
    
    def test_register_page_loads(self):
        """Test that registration page loads successfully"""
        response = self.client.get(self.register_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'accounts/register.html')
    
    def test_successful_registration(self):
        """Test successful user registration"""
        response = self.client.post(self.register_url, self.valid_user_data)
        
        # Check user was created
        self.assertEqual(User.objects.count(), 1)
        user = User.objects.first()
        
        # Check user details
        self.assertEqual(user.full_name, 'Test User')
        self.assertEqual(user.email, 'testuser@example.com')
        self.assertEqual(user.city, 'Karachi')
        self.assertEqual(user.na_no, 'NA-250')
        self.assertEqual(user.phone_number, '03001234567')
        # Username should be phone number without spaces/dashes
        self.assertEqual(user.username, '03001234567')
        
        # Check password is hashed
        self.assertTrue(user.check_password('TestPass123!'))
        
        # Check user is logged in automatically
        self.assertTrue(response.wsgi_request.user.is_authenticated)
        
        # Check redirect to home
        self.assertRedirects(response, reverse('home'))
    

    def test_registration_password_mismatch(self):
        """Test registration fails when passwords don't match"""
        data = self.valid_user_data.copy()
        data['password2'] = 'DifferentPass123!'
        
        response = self.client.post(self.register_url, data)
        
        # Should stay on registration page
        self.assertEqual(response.status_code, 200)
        # No user should be created
        self.assertEqual(User.objects.count(), 0)
    
    def test_registration_missing_required_fields(self):
        """Test registration fails with missing required fields"""
        data = self.valid_user_data.copy()
        del data['full_name']
        
        response = self.client.post(self.register_url, data)
        
        # Should stay on registration page
        self.assertEqual(response.status_code, 200)
        # No user should be created
        self.assertEqual(User.objects.count(), 0)
    
    def test_registration_form_validation(self):
        """Test registration form validation"""
        # Valid form
        form = RegistrationForm(data=self.valid_user_data)
        self.assertTrue(form.is_valid())
        
        # Invalid - password mismatch
        invalid_data = self.valid_user_data.copy()
        invalid_data['password2'] = 'WrongPassword'
        form = RegistrationForm(data=invalid_data)
        self.assertFalse(form.is_valid())
    
    def test_redirect_if_already_logged_in(self):
        """Test that logged-in users are redirected from registration"""
        # Create and login user
        user = User.objects.create_user(
            username='testuser',
            password='TestPass123!'
        )
        self.client.login(username='testuser', password='TestPass123!')
        
        # Try to access registration page
        response = self.client.get(self.register_url)
        
        # Should redirect to home
        self.assertEqual(response.status_code, 302)


class UserLoginTests(TestCase):
    """Test cases for user login functionality"""
    
    def setUp(self):
        """Set up test client and test user"""
        self.client = Client()
        self.signin_url = reverse('accounts:signin')
        
        # Create test user
        self.test_user = User.objects.create_user(
            username='03001234567',
            full_name='Test User',
            phone_number='03001234567',
            password='TestPass123!'
        )
    
    def test_signin_page_loads(self):
        """Test that signin page loads successfully"""
        response = self.client.get(self.signin_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'accounts/signin.html')
    
    def test_successful_login(self):
        """Test successful user login"""
        response = self.client.post(self.signin_url, {
            'username': '03001234567',
            'password': 'TestPass123!'
        })
        
        # Check user is logged in
        self.assertTrue(response.wsgi_request.user.is_authenticated)
        self.assertEqual(response.wsgi_request.user.username, '03001234567')
        
        # Check redirect to home
        self.assertRedirects(response, reverse('home'))
    
    def test_login_with_wrong_password(self):
        """Test login fails with wrong password"""
        response = self.client.post(self.signin_url, {
            'username': '03001234567',
            'password': 'WrongPassword'
        })
        
        # Should stay on signin page
        self.assertEqual(response.status_code, 200)
        # User should not be authenticated
        self.assertFalse(response.wsgi_request.user.is_authenticated)
    
    def test_login_with_nonexistent_user(self):
        """Test login fails with nonexistent username"""
        response = self.client.post(self.signin_url, {
            'username': 'nonexistent',
            'password': 'TestPass123!'
        })
        
        # Should stay on signin page
        self.assertEqual(response.status_code, 200)
        # User should not be authenticated
        self.assertFalse(response.wsgi_request.user.is_authenticated)
    
    def test_login_with_empty_credentials(self):
        """Test login fails with empty credentials"""
        response = self.client.post(self.signin_url, {
            'username': '',
            'password': ''
        })
        
        # Should stay on signin page
        self.assertEqual(response.status_code, 200)
        # User should not be authenticated
        self.assertFalse(response.wsgi_request.user.is_authenticated)
    
    def test_admin_login_redirect(self):
        """Test that admin users are redirected to admin dashboard"""
        # Create admin user
        admin_user = User.objects.create_user(
            username='Admin@99',
            password='Mubeen@88',
            is_staff=True,
            is_superuser=True
        )
        
        response = self.client.post(self.signin_url, {
            'username': 'Admin@99',
            'password': 'Mubeen@88'
        })
        
        # Should redirect to admin dashboard
        self.assertRedirects(response, reverse('voting:admin_dashboard'))
    
    def test_redirect_if_already_logged_in(self):
        """Test that logged-in users are redirected from signin"""
        # Login user
        self.client.login(username='03001234567', password='TestPass123!')
        
        # Try to access signin page
        response = self.client.get(self.signin_url)
        
        # Should redirect to home
        self.assertEqual(response.status_code, 302)


class UserLogoutTests(TestCase):
    """Test cases for user logout functionality"""
    
    def setUp(self):
        """Set up test client and test user"""
        self.client = Client()
        self.logout_url = reverse('accounts:logout')
        
        # Create and login test user
        self.test_user = User.objects.create_user(
            username='testuser',
            password='TestPass123!'
        )
        self.client.login(username='testuser', password='TestPass123!')
    
    def test_successful_logout(self):
        """Test successful user logout"""
        # Verify user is logged in
        response = self.client.get(reverse('home'))
        self.assertTrue(response.wsgi_request.user.is_authenticated)
        
        # Logout
        response = self.client.get(self.logout_url)
        
        # Check redirect to signin
        self.assertRedirects(response, reverse('accounts:signin'))
        
        # Verify user is logged out
        response = self.client.get(reverse('home'))
        self.assertFalse(response.wsgi_request.user.is_authenticated)


class CustomUserModelTests(TestCase):
    """Test cases for CustomUser model"""
    
    def test_create_user(self):
        """Test creating a regular user"""
        user = User.objects.create_user(
            username='testuser',
            full_name='Test User',
            email='test@example.com',
            password='TestPass123!'
        )
        
        self.assertEqual(user.username, 'testuser')
        self.assertEqual(user.full_name, 'Test User')
        self.assertEqual(user.email, 'test@example.com')
        self.assertTrue(user.check_password('TestPass123!'))
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
    
    def test_create_superuser(self):
        """Test creating a superuser"""
        admin = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='AdminPass123!'
        )
        
        self.assertEqual(admin.username, 'admin')
        self.assertTrue(admin.is_staff)
        self.assertTrue(admin.is_superuser)
    
    def test_user_string_representation(self):
        """Test user __str__ method"""
        user = User.objects.create_user(
            username='testuser',
            password='TestPass123!'
        )
        
        self.assertEqual(str(user), 'testuser')
