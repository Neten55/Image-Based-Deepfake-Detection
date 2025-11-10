import os
import time
from pathlib import Path
from django.core.management.base import BaseCommand
from django.conf import settings


class Command(BaseCommand):
    help = 'Remove files in MEDIA_ROOT/uploads older than N days.'

    def add_arguments(self, parser):
        parser.add_argument('--days', type=int, default=None,
                            help='Age in days to consider a file old. Defaults to settings.UPLOAD_CLEANUP_DAYS.')
        parser.add_argument('--dry-run', action='store_true', help='Show files that would be deleted without deleting.')
        parser.add_argument('--verbose', action='store_true', help='Verbose output.')

    def handle(self, *args, **options):
        days = options['days'] if options['days'] is not None else getattr(settings, 'UPLOAD_CLEANUP_DAYS', 7)
        dry_run = options['dry_run']
        verbose = options['verbose']

        uploads_dir = Path(settings.MEDIA_ROOT) / 'uploads'
        if not uploads_dir.exists():
            self.stdout.write(self.style.WARNING(f'Uploads directory not found: {uploads_dir}'))
            return

        cutoff = time.time() - (days * 86400)
        candidates = []

        for path in uploads_dir.rglob('*'):
            if path.is_file():
                try:
                    mtime = path.stat().st_mtime
                except OSError:
                    continue
                if mtime < cutoff:
                    candidates.append(path)

        if not candidates:
            self.stdout.write(self.style.SUCCESS(f'No files older than {days} days found.'))
            return

        removed = 0
        for path in candidates:
            if dry_run:
                self.stdout.write(f'[DRY-RUN] Would remove: {path}')
            else:
                try:
                    path.unlink()
                    removed += 1
                    if verbose:
                        self.stdout.write(self.style.SUCCESS(f'Removed: {path}'))
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f'Failed to remove {path}: {e}'))

        if dry_run:
            self.stdout.write(self.style.WARNING(f'{len(candidates)} files would be removed (dry-run).'))
        else:
            self.stdout.write(self.style.SUCCESS(f'Removed {removed} files from uploads (older than {days} days).'))
