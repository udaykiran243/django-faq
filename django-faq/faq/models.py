from django.db import models
from ckeditor.fields import RichTextField
from django.core.cache import cache
from googletrans import Translator

translator = Translator()

class FAQ(models.Model):
    question = models.TextField()
    answer = RichTextField()
    question_hi = models.TextField(blank=True, null=True)
    question_bn = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def translate_text(self, text, lang):
        """Translate text dynamically"""
        if not text:
            return None
        cache_key = f'translation_{self.id}_{lang}'
        cached_translation = cache.get(cache_key)

        if cached_translation:
            return cached_translation

        try:
            translated_text = translator.translate(text, dest=lang).text
            cache.set(cache_key, translated_text, timeout=86400)
            return translated_text
        except Exception:
            return text  # Fallback to original text
        translator = Translator()
        try:
            return translator.translate(self.question, dest=lang_code).text
        except Exception:
            return self.question  # Fallback to English
    def get_question(self, lang='en'):
        """Retrieve the translated question"""
        if lang == 'hi' and self.question_hi:
            return self.question_hi
        elif lang == 'bn' and self.question_bn:
            return self.question_bn
        return self.question

    def save(self, *args, **kwargs):
        """Automatically translate on save"""
        if not self.question_hi:
            self.question_hi = self.translate_text(self.question, 'hi')
        if not self.question_bn:
            self.question_bn = self.translate_text(self.question, 'bn')
        super().save(*args, **kwargs)

    def __str__(self):
        return self.question[:50]


