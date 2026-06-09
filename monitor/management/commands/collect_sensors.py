from django.core.management.base import BaseCommand

from monitor.models import Measurement
from sensors.fake_sensor import read_environment


class Command(BaseCommand):
    help = "Collect one environmental measurement and save it to the database."

    def handle(self, *args, **options):
        data = read_environment()

        measurement = Measurement.objects.create(
            temperature=data["temperature"],
            humidity=data["humidity"],
            brightness=data["brightness"],
            noise_level=data["noise_level"],
        )

        self.stdout.write(self.style.SUCCESS("Saved measurement:"))
        self.stdout.write(f"Temperature: {measurement.temperature} °C")
        self.stdout.write(f"Humidity: {measurement.humidity} %")
        self.stdout.write(f"Brightness: {measurement.brightness} lux")
        self.stdout.write(f"Noise level: {measurement.noise_level}")