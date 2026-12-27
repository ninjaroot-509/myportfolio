from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Contactus


@override_settings(ADMINS=[("Test", "admin@example.invalid")])
class ContactTests(TestCase):
    def test_contact_redirects_after_one_submission(self):
        url = reverse("index")
        response = self.client.post(url, {
            "first_name": "Test", "last_name": "Contact",
            "email": "sender@example.invalid", "subject": "Hello",
            "message": "Fixture only",
        })
        self.assertRedirects(response, url, fetch_redirect_response=False)
        self.assertEqual(Contactus.objects.count(), 1)
        self.assertEqual(len(mail.outbox), 1)
