from django.core.management.base import BaseCommand
from voting.models import ElectionCategory, Candidate
import os
from django.conf import settings


class Command(BaseCommand):
    help = 'Populate sample election data with Pakistani candidates'

    def handle(self, *args, **kwargs):
        self.stdout.write('Creating election categories and candidates...')
        
        # Clear existing data
        Candidate.objects.all().delete()
        ElectionCategory.objects.all().delete()
        
        # Create Categories
        presidential = ElectionCategory.objects.create(
            name='Presidential Election',
            description='National President Election',
            order=1
        )
        
        # Add Candidates with images from static folder
        
        # Presidential Election
        Candidate.objects.create(
            category=presidential,
            name='Imran Khan',
            party='PTI',
            photo='images/ImranKhan.webp',
            order=1
        )
        
        Candidate.objects.create(
            category=presidential,
            name='Nawaz Sharif',
            party='PML-N',
            photo='images/NawazSharif.jpg',
            order=2
        )
        
        self.stdout.write(self.style.SUCCESS('Successfully created election data!'))
        self.stdout.write(f'Created {ElectionCategory.objects.count()} categories')
        self.stdout.write(f'Created {Candidate.objects.count()} candidates')
