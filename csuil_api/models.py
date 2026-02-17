from django.db import models

# Create your models here.


COMPETITION_LEVEL_CHOICES = [
    ("invA", "Invitational A"),
    ("invB", "Invitational B"),
    ("district", "District"),
    ("state", "State"),
    ("custom", "Custom"),
]


class Competition(models.Model):
    year = models.CharField(max_length=50, unique=True, primary_key=True)
    level = models.CharField(choices=COMPETITION_LEVEL_CHOICES)
    student_packet_url = models.URLField()
    data_file_url = models.URLField()

    def generate_id(self):
        return f"{self.year}{self.level}"

    def save(self, *args, **kwargs):
        self.id = self.generate_id()
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.generate_id()
