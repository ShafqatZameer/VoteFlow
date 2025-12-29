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
        
        parliamentary_x = ElectionCategory.objects.create(
            name='Parliamentary District [X]',
            description='Parliamentary District X Representative',
            order=2
        )
        
        parliamentary_c = ElectionCategory.objects.create(
            name='Parliamentary C',
            description='Parliamentary C District Representative',
            order=3
        )
        
        local_mayor = ElectionCategory.objects.create(
            name='Local Council - Mayor',
            description='Local Council Mayor Election',
            order=4
        )
        
        state_referendum = ElectionCategory.objects.create(
            name='State Referendum - Clean Energy Act',
            description='Vote on Clean Energy Act',
            order=5
        )
        
        school_board = ElectionCategory.objects.create(
            name='School Board Trustee',
            description='School Board Trustee Election',
            order=6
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
        
        # Parliamentary District X
        Candidate.objects.create(
            category=parliamentary_x,
            name='Asif Ali Zardari',
            party='PPP',
            photo='images/Zardari.webp',
            order=1
        )
        
        Candidate.objects.create(
            category=parliamentary_x,
            name='Siraj-ul-Haq',
            party='JI',
            photo='images/Siraj-ul-Haq.jpg',
            order=2
        )
        
        # Parliamentary C
        Candidate.objects.create(
            category=parliamentary_c,
            name='Altaf Hussain',
            party='MQM',
            photo='images/AlatafHussain.jpg',
            order=1
        )
        
        Candidate.objects.create(
            category=parliamentary_c,
            name='Maria Rodriguez',
            party='Independent',
            order=2
        )
        
        # Local Council Mayor
        Candidate.objects.create(
            category=local_mayor,
            name='Ben Carter',
            party='Local Party',
            order=1
        )
        
        Candidate.objects.create(
            category=local_mayor,
            name='John Smith',
            party='City Council',
            order=2
        )
        
        # State Referendum
        Candidate.objects.create(
            category=state_referendum,
            name='Yes - Support the Act',
            party='',
            order=1
        )
        
        Candidate.objects.create(
            category=state_referendum,
            name='No - Oppose the Act',
            party='',
            order=2
        )
        
        # School Board
        Candidate.objects.create(
            category=school_board,
            name='Sarah Lee',
            party='Education First',
            order=1
        )
        
        Candidate.objects.create(
            category=school_board,
            name='Michael Brown',
            party='School Improvement',
            order=2
        )
        
        self.stdout.write(self.style.SUCCESS('Successfully created election data!'))
        self.stdout.write(f'Created {ElectionCategory.objects.count()} categories')
        self.stdout.write(f'Created {Candidate.objects.count()} candidates')
