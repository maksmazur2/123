from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Courses(models.Model):
    course_code = models.CharField(max_length=255, null=True)
    course_sn = models.CharField(max_length=100, null=True)
    course_fn = models.CharField(max_length=255, null=True)
    posting_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.course_code

class Rooms(models.Model):
    seater = models.CharField(max_length=100, null=True)
    room_no = models.CharField(max_length=100, null=True)
    fees = models.CharField(max_length=255, null=True)
    category = models.CharField(max_length=50, null=True, blank=True)  # individual | group | quiet
    zone = models.CharField(max_length=100, null=True, blank=True)
    max_capacity = models.PositiveIntegerField(null=True, blank=True)
    floor = models.CharField(max_length=50, null=True, blank=True)
    is_accessible = models.BooleanField(default=False)
    has_power = models.BooleanField(default=True)
    posting_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.room_no or 'Room'} ({self.seater} seaters)"

class States(models.Model):
    statename = models.CharField(max_length=255, null=True)

    def __str__(self):
        return self.statename

class Userregistration(models.Model):
    users = models.ForeignKey(User, on_delete=models.CASCADE)
    regNo = models.IntegerField(null=True)
    gender = models.CharField(max_length=50, null=True)
    contactNo = models.CharField(max_length=15, null=True)
    image = models.FileField(max_length=200, null=True)
    faculty = models.CharField(max_length=100, null=True, blank=True)
    permAddress = models.CharField(max_length=350, null=True, blank=True)
    regDate = models.DateField(null=True)
    updationDate = models.DateTimeField(auto_now_add=True)

class Registration(models.Model):
    rooms = models.ForeignKey(Rooms, on_delete=models.CASCADE)
    foodstatus = models.CharField(max_length=100, null=True)
    stayfrom = models.DateField(null=True, blank=True)
    start_time = models.TimeField(null=True, blank=True)
    end_time = models.TimeField(null=True, blank=True)
    duration = models.CharField(max_length=50, null=True)
    course = models.ForeignKey(Courses, on_delete=models.CASCADE, null=True, blank=True)
    userreg = models.ForeignKey(Userregistration, on_delete=models.CASCADE)
    egycontactno = models.CharField(max_length=15, null=True)
    guardianName = models.CharField(max_length=250, null=True)
    guardianRelation = models.CharField(max_length=250, null=True)
    guardianContactno = models.CharField(max_length=15, null=True)
    corresAddress = models.CharField(max_length=350, null=True)
    corresCIty = models.CharField(max_length=100, null=True)
    corresState = models.CharField(max_length=100, null=True)
    corresPincode = models.CharField(max_length=50, null=True)
    pmntAddress = models.CharField(max_length=350, null=True)
    pmntCity = models.CharField(max_length=100, null=True)
    pmnatetState = models.CharField(max_length=100, null=True)
    pmntPincode = models.CharField(max_length=50, null=True)
    postingDate = models.DateField(null=True)
    updationDate = models.DateField(null=True)



