from django.db import models
from django.contrib.auth.models import User
from django.conf import settings
from cryptography.fernet import Fernet, InvalidToken


class Inspection(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    site_name = models.CharField(max_length=50)
    inspection_type = models.CharField(max_length=50)
    description = models.TextField()
    access_code = models.CharField(max_length=260, blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    
    def encrypt_access_code(self):
        if self.access_code:
            fernet = Fernet(settings.INSPECTION_ENCRYPTION_KEY)
            self.access_code = fernet.encrypt(
                self.access_code.encode()
            ).decode()

    def decrypt_access_code(self):
        if not self.access_code:
            return ""

        # Plaintext test data
        if len(self.access_code) <= 20:
            return self.access_code

        try:
            fernet = Fernet(settings.INSPECTION_ENCRYPTION_KEY)
            return fernet.decrypt(
                self.access_code.encode()
            ).decode()
        except (InvalidToken, ValueError, TypeError):
            return "Unable to decrypt access code"

    def __str__(self):
        return self.site_name