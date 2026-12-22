import re

from django.core import mail
from django.test import TestCase
from django.urls import reverse

from Core.models import User


class PasswordResetTests(TestCase):
    def test_full_reset_flow(self):
        user = User.objects.create_user(
            email='reader@example.test', password='Old-Test-Pass-91', user_type=1
        )
        self.assertEqual(self.client.get(reverse('password_reset')).status_code, 200)
        response = self.client.post(
            reverse('password_reset'), {'email': user.email}, follow=True
        )
        self.assertEqual(response.status_code, 200)

        link = re.search(r'/reset/[^\s]+/', mail.outbox[0].body).group()
        confirm = self.client.get(link, follow=True)
        response = self.client.post(
            confirm.redirect_chain[-1][0],
            {'new_password1': 'New-Test-Pass-47', 'new_password2': 'New-Test-Pass-47'},
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        user.refresh_from_db()
        self.assertTrue(user.check_password('New-Test-Pass-47'))
