from django.db import models

# Create your models here.

class Measurement(models.Model):
    measured_at = models.DateTimeField(auto_now_add=True)

    temperature = models.FloatField()
    humidity = models.FloatField()
    brightness = models.FloatField()
    noise_level = models.FloatField()

    def __str__(self):
        return (
            f"{self.measured_at} | "
            f"{self.temperature}°C | "
            f"{self.humidity}% | "
            f"{self.brightness} lux | "
            f"noise={self.noise_level}"
        )