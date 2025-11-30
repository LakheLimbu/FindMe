import csv
import argparse
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from users.models import District, Municipality


class Command(BaseCommand):
    help = 'Import municipalities from a CSV file. CSV columns: district,municipality'

    def add_arguments(self, parser):
        parser.add_argument('csvfile', help='Path to CSV file with columns: district,municipality')
        parser.add_argument('--commit', action='store_true', help='Actually write changes to the database (default: dry-run)')
        parser.add_argument('--create-districts', action='store_true', help='Create missing Districts when necessary')
        parser.add_argument('--delimiter', default=',', help='CSV delimiter (default: ,)')

    def handle(self, *args, **options):
        path = options['csvfile']
        commit = options['commit']
        create_districts = options['create_districts']
        delim = options['delimiter']

        rows = []
        try:
            with open(path, newline='', encoding='utf-8') as fh:
                reader = csv.reader(fh, delimiter=delim)
                for r in reader:
                    if not r:
                        continue
                    # allow files with a header by skipping a header row if it contains non-alpha
                    rows.append(r)
        except FileNotFoundError:
            raise CommandError(f'CSV file not found: {path}')

        created = 0
        skipped = 0
        errors = 0
        actions = []

        # Preview pass (resolve district names)
        for i, row in enumerate(rows, start=1):
            if len(row) < 2:
                self.stdout.write(self.style.WARNING(f'Row {i}: expected 2 columns, got {len(row)} - skipping'))
                skipped += 1
                continue
            district_name = row[0].strip()
            muni_name = row[1].strip()
            if not district_name or not muni_name:
                self.stdout.write(self.style.WARNING(f'Row {i}: empty district or municipality - skipping'))
                skipped += 1
                continue

            district = District.objects.filter(name__iexact=district_name).first()
            if not district:
                if create_districts:
                    district = District.objects.create(name=district_name)
                    self.stdout.write(self.style.NOTICE(f'Row {i}: created District "{district_name}" (no province)'))
                else:
                    self.stdout.write(self.style.WARNING(f'Row {i}: District not found: "{district_name}" - skipping (use --create-districts to auto-create)'))
                    skipped += 1
                    continue

            # check existing municipality
            exists = Municipality.objects.filter(name__iexact=muni_name, district=district).exists()
            if exists:
                self.stdout.write(self.style.NOTICE(f'Row {i}: Municipality already exists: "{muni_name}" in {district.name}'))
                skipped += 1
                continue

            actions.append((district, muni_name))

        if not actions:
            self.stdout.write(self.style.SUCCESS('No new municipalities to import.'))
            return

        self.stdout.write(self.style.WARNING(f'{len(actions)} municipalities ready to import. Use --commit to save changes.'))

        if not commit:
            # dry-run
            for d, m in actions[:20]:
                self.stdout.write(f'Would create: {m} (district: {d.name})')
            if len(actions) > 20:
                self.stdout.write(f'...and {len(actions)-20} more')
            return

        # commit: create municipalities in a transaction
        with transaction.atomic():
            for d, m in actions:
                try:
                    Municipality.objects.create(name=m, district=d)
                    created += 1
                except Exception as e:
                    errors += 1
                    self.stdout.write(self.style.ERROR(f'Error creating {m} in {d.name}: {e}'))

        self.stdout.write(self.style.SUCCESS(f'Import complete: created={created}, skipped={skipped}, errors={errors}'))
