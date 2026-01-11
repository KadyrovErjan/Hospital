from .models import MedicalRecord
from modeltranslation.translator import TranslationOptions,register

@register(MedicalRecord)
class ProductTranslationOptions(TranslationOptions):
    fields = ('diagnosis', 'treatment', 'prescribed_medication')

