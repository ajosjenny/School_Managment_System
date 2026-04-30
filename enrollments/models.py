from django.db import models
from students.models import Student
from subjects.models import Subject


class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    date_enrolled = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20)
    grade = models.FloatField(null=True, blank=True)

    class Meta:
        ordering = ['-id']

    def __str__(self):
        return str(self.student)
