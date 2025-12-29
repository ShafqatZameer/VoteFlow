from django.core.management.base import BaseCommand
from accounts.models import CustomUser


class Command(BaseCommand):
    help = 'Create admin user with hardcoded credentials'

    def handle(self, *args, **kwargs):
        username = 'Admin@99'
        password = 'Mubeen@88'
        
        # Check if admin already exists
        if CustomUser.objects.filter(username=username).exists():
            self.stdout.write(self.style.WARNING(f'Admin user "{username}" already exists'))
            return
        
        # Create admin user
        admin_user = CustomUser.objects.create_user(
            username=username,
            password=password,
            email='admin@voteflow.com',
            is_staff=True,
            is_superuser=True
        )
        
        self.stdout.write(self.style.SUCCESS(f'Successfully created admin user: {username}'))
        self.stdout.write(f'Password: {password}')
