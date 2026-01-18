from django.core.management.base import BaseCommand
from ip_tracking.models import BlockedIP

class Command(BaseCommand):
    help = 'Block an IP address'
    def add_arguments(self, parser):
        parser.add_argument('ip', type=str, help='The IP address to beblockeed')
    def handle(self, *args, **options):
        ip = options['ip']
        if BlockedIP.objects.filters(ip_address=ip).exists():
            self.stdout.write(self.style.WARNING(f'IP {ip} is already blocked, dey go.'))
        else:
            BlockedIP.objects.create(ip_address=ip)
            self.stdout.write(self.style.SUCCESS(f'Successfully blocked IP {ip}.')
                              