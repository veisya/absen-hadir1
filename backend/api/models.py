from django.db import models

class Attendee(models.Model):
    name = models.CharField(max_length=100)
    prodi = models.CharField(max_length=100)
    semester = models.IntegerField()
    room = models.CharField(max_length=50)
    date = models.DateField() # Tanggal manual dari input
    time = models.TimeField(auto_now_add=True) # Jam otomatis saat submit

    def str(self):
        return self.name