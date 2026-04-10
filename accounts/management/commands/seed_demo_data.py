from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from accounts.models import UserProfile
from students.models import Student

class Command(BaseCommand):
    help = 'Seeds the database with initial demo data: roles and profiles'

    def handle(self, *args, **kwargs):
        users = [
            {'username': 'student1',  'role': 'student',  'name': 'Santhosh Student'},
            {'username': 'warden1',   'role': 'warden',   'name': 'Warden Kumar'},
            {'username': 'security1', 'role': 'security', 'name': 'Security Guard 1'},
            {'username': 'faculty1',  'role': 'faculty',  'name': 'Faculty Advisor'},
        ]

        password = 'test1234'

        for u in users:
            # 1. Get or Create User
            user, created = User.objects.get_or_create(username=u['username'])
            if created:
                user.set_password(password)
                user.save()
                self.stdout.write(self.style.SUCCESS(f"Created user: {u['username']}"))
            else:
                self.stdout.write(self.style.WARNING(f"User {u['username']} already exists"))

            # 2. Get or Create Profile
            profile, p_created = UserProfile.objects.get_or_create(user=user)
            if p_created:
                profile.role = u['role']
                profile.save()
                self.stdout.write(self.style.SUCCESS(f"Created profile for {u['username']} with role {u['role']}"))
            else:
                # Ensure role is set correctly even if profile existed
                profile.role = u['role']
                profile.save()
                self.stdout.write(self.style.WARNING(f"Profile for {u['username']} already exists (Updated role to {u['role']})"))

            # 3. Create Student record if it's a student (to avoid dashboard errors)
            if u['role'] == 'student':
                # Use a specific roll number for the demo student if needed
                roll = "ES24AD141"
                Student.objects.get_or_create(
                    roll_number=roll,
                    defaults={
                        'name': u['name'],
                        'department': 'Artificial Intelligence',
                        'room_number': '302',
                        'phone': '9876543210',
                        'parent_phone': '9876543211',
                        'email': 'student1@example.com'
                    }
                )
                self.stdout.write(self.style.SUCCESS(f"Ensured Student record exists for {roll}"))

        self.stdout.write(self.style.SUCCESS("Demo data seeding completed!"))
