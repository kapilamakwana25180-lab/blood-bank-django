from django.contrib.auth.models import User
from django.db import models

BLOOD_GROUPS = [(g, g) for g in ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]]


class Donor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUPS)
    age = models.PositiveIntegerField()
    phone = models.CharField(max_length=15)
    city = models.CharField(max_length=60)
    last_donated = models.DateField(null=True, blank=True)
    available = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["full_name"]

    def __str__(self):
        return f"{self.full_name} ({self.blood_group})"


class BloodStock(models.Model):
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUPS, unique=True)
    units = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["blood_group"]

    def __str__(self):
        return f"{self.blood_group}: {self.units} units"


class BloodRequest(models.Model):
    STATUS = [("Pending", "Pending"), ("Approved", "Approved"), ("Rejected", "Rejected")]
    requester = models.ForeignKey(User, on_delete=models.CASCADE)
    patient_name = models.CharField(max_length=100)
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUPS)
    units = models.PositiveIntegerField(default=1)
    hospital = models.CharField(max_length=120)
    city = models.CharField(max_length=60)
    phone = models.CharField(max_length=15)
    status = models.CharField(max_length=10, choices=STATUS, default="Pending")
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return f"{self.patient_name} needs {self.units} x {self.blood_group}"
