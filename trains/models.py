from django.db import models
from django.utils import timezone


class City(models.Model):
    name = models.CharField(max_length=100, unique=True)
    state = models.CharField(max_length=100, blank=True, null=True)
    country = models.CharField(max_length=100, default='India')
    
    class Meta:
        verbose_name_plural = "Cities"
    
    def __str__(self):
        return self.name


class Station(models.Model):
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=10, unique=True)
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='stations')
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    
    def __str__(self):
        return f"{self.name} ({self.code})"


class Train(models.Model):
    TRAIN_TYPES = [
        ('EXP', 'Express'),
        ('SUP', 'Superfast'),
        ('RAJ', 'Rajdhani'),
        ('SHA', 'Shatabdi'),
        ('DUR', 'Duronto'),
        ('LOC', 'Local'),
        ('PAS', 'Passenger'),
    ]
    
    number = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=200)
    train_type = models.CharField(max_length=3, choices=TRAIN_TYPES, default='EXP')
    source_station = models.ForeignKey(Station, on_delete=models.CASCADE, related_name='trains_from')
    destination_station = models.ForeignKey(Station, on_delete=models.CASCADE, related_name='trains_to')
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    running_days = models.CharField(max_length=7, default='1111111', help_text='7 chars: Mon-Sun, 1=runs, 0=doesn\'t run')
    
    def __str__(self):
        return f"{self.number} - {self.name}"
    
    def get_running_days_display(self):
        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        running_days = []
        for i, char in enumerate(self.running_days):
            if char == '1':
                running_days.append(days[i])
        return ', '.join(running_days)


class Route(models.Model):
    train = models.ForeignKey(Train, on_delete=models.CASCADE, related_name='routes')
    station = models.ForeignKey(Station, on_delete=models.CASCADE)
    arrival_time = models.TimeField(blank=True, null=True)
    departure_time = models.TimeField(blank=True, null=True)
    stop_number = models.PositiveIntegerField()
    distance_from_source = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    platform = models.CharField(max_length=10, blank=True, null=True)
    
    class Meta:
        ordering = ['train', 'stop_number']
        unique_together = ['train', 'station']
    
    def __str__(self):
        return f"{self.train.number} - {self.station.name} (Stop {self.stop_number})"
