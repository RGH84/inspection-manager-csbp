from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from inspections.models import Inspection


class Command(BaseCommand):

    def handle(self, *args, **options):

        users = [
            ("inspector1", "Inspector123!"),
            ("inspector2", "Inspector456!"),
        ]

        for username, password in users:
            user, created = User.objects.get_or_create(
                username=username
            )

            if created:
                user.set_password(password)
                user.save()

        data = [
            (
                "inspector1",
                "Industrial hall",
                "Verification inspection",
                "Missing protective covers on the distribution board.",
                "1234"
            ),
            (
                "inspector1",
                "Office building",
                "Periodic inspection",
                "Damaged electrical installation.",
                "2345"
            ),
            (
                "inspector1",
                "Kindergarten",
                "Periodic inspection",
                "Missing electrical drawings.",
                "3456"
            ),
            (
                "inspector2",
                "School building",
                "Periodic inspection",
                "Damaged socket outlet.",
                "4567"
            ),
            (
                "inspector2",
                "Warehouse",
                "Verification inspection",
                "Missing cable supports.",
                "5678"
            ),
            (
                "inspector2",
                "Sports hall",
                "Periodic inspection",
                "Missing distribution board labels.",
                "6789"
            ),
        ]

        for username, site, inspection_type, description, code in data:

            user = User.objects.get(username=username)

            if Inspection.objects.filter(
                user=user,
                site_name=site
            ).exists():
                continue

            inspection = Inspection(
                user=user,
                site_name=site,
                inspection_type=inspection_type,
                description=description,
                access_code=code
            )

            inspection.encrypt_access_code()
            inspection.save()

        self.stdout.write("Example inspections created.")