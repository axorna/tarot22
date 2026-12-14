from django.db import models

class Card(models.Model):
    class Suit(models.TextChoices):
        WANDS = "WANDS", "Wands"
        CUPS = "CUPS", "Cups"
        SWORDS = "SWORDS", "Swords"
        PENTACLES = "PENTACLES", "Pentacles"

    # the ids are made automatically by Django
    name = models.CharField(max_length=50)
    suit = models.CharField(
        max_length=20,
        choices=Suit.choices,
        null=True,
        blank=True
    )
    major_arcana = models.BooleanField()

    def __str__(self):
        return self.name
