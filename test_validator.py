import unittest
from validator import validate_registration

class TestRegistration(unittest.TestCase):

    def test_valid_registration(self):
        self.assertTrue(validate_registration("Alper","Oztekin","alper@test.com","01/01/2000","Password123","Password123"))

    def test_empty_first_name(self):
        self.assertFalse(validate_registration("","Oztekin","alper@test.com","01/01/2000","Password123","Password123"))

    def test_empty_last_name(self):
        self.assertFalse(validate_registration("Alper","","alper@test.com","01/01/2000","Password123","Password123"))

    def test_invalid_email_no_at(self):
        self.assertFalse(validate_registration("Alper","Oztekin","alpertest.com","01/01/2000","Password123","Password123"))

    def test_invalid_email_no_domain(self):
        self.assertFalse(validate_registration("Alper","Oztekin","alper@","01/01/2000","Password123","Password123"))

    def test_invalid_dob_format(self):
        self.assertFalse(validate_registration("Alper","Oztekin","alper@test.com","01-01-2000","Password123","Password123"))

    def test_future_dob(self):
        self.assertFalse(validate_registration("Alper","Oztekin","alper@test.com","01/01/2050","Password123","Password123"))

    def test_invalid_dob_day(self):
        self.assertFalse(validate_registration("Alper","Oztekin","alper@test.com","32/01/2000","Password123","Password123"))

    def test_password_exact_8_chars(self):
        self.assertTrue(validate_registration("Alper","Oztekin","alper@test.com","01/01/2000","12345678","12345678"))

    def test_password_7_chars(self):
        self.assertFalse(validate_registration("Alper","Oztekin","alper@test.com","01/01/2000","1234567","1234567"))

    def test_passwords_do_not_match(self):
        self.assertFalse(validate_registration("Alper","Oztekin","alper@test.com","01/01/2000","Password123","Password321"))

    def test_empty_confirm_password(self):
        self.assertFalse(validate_registration("Alper","Oztekin","alper@test.com","01/01/2000","Password123",""))

    def test_empty_password(self):
        self.assertFalse(validate_registration("Alper","Oztekin","alper@test.com","01/01/2000","",""))

    def test_empty_email(self):
        self.assertFalse(validate_registration("Alper","Oztekin","","01/01/2000","Password123","Password123"))

    def test_very_long_password(self):
        long_pass = "a" * 100
        self.assertTrue(validate_registration("Alper","Oztekin","alper@test.com","01/01/2000",long_pass,long_pass))


if __name__ == "__main__":
    unittest.main()
