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

class Reading(models.Model):
    reading_title = models.CharField(max_length=150)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now =True)
    card_count = models.PositiveSmallIntegerField()
    description = models.TextField(blank=True)

    def __str__(self):
        return self.reading_title

class ReadingCard(models.Model):
    reading = models.ForeignKey(
        Reading,
        on_delete=models.CASCADE,
        related_name="cards_in_reading"     # helps to get all tarot cards in a reading
    )

    card = models.ForeignKey(
        Card,
        on_delete=models.CASCADE,
        related_name="reading_history"      # gets all readings a tarot card is associated with
    )

    def __str__(self):
        return f"{self.card.name} - Reading #{self.reading.id}"