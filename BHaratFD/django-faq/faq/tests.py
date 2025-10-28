# from django.test import TestCase
# from .models import FAQ

# class FAQModelTest(TestCase):
#     def setUp(self):
#         self.faq = FAQ.objects.create(question="What is Django?", answer="Django is a web framework.")

#     def test_question_translation(self):
#         translated_hi = self.faq.get_question('hi')
#         self.assertIsNotNone(translated_hi)

#     def test_faq_creation(self):
#         self.assertEqual(self.faq.question, "What is Django?")


from django.test import TestCase
from unittest.mock import patch
from .models import FAQ

class FAQModelTest(TestCase):
    def setUp(self):
        self.faq = FAQ.objects.create(
            question="What is Django?",
            answer="Django is a web framework."
        )

    def test_faq_creation(self):
        """Test if FAQ is created correctly"""
        self.assertEqual(self.faq.question, "What is Django?")
        self.assertEqual(self.faq.answer, "Django is a web framework.")

    @patch('faq.models.Translator.translate')  # Mock Google Translate API call
    def test_question_translation(self, mock_translate):
        """Test if translation works correctly"""
        mock_translate.return_value.text = "डिजैंगो क्या है?"  # Mock Hindi translation

        translated_hi = self.faq.get_translated_question('hi')  # ✅ Use correct method
        self.assertEqual(translated_hi, "डिजैंगो क्या है?")  # Check expected output

    def test_fallback_to_english(self):
        """Test if fallback to English works when translation is missing"""
        translated_fr = self.faq.get_translated_question('fr')  # French translation not available
        self.assertEqual(translated_fr, self.faq.question)  # Should return English question
