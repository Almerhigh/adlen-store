from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet


class ProductImageFormSet(BaseInlineFormSet):
    def clean(self):
        super().clean()

        if any(self.errors):
            return

        main_count = 0

        for form in self.forms:
            if not form.cleaned_data:
                continue

            if form.cleaned_data.get("DELETE"):
                continue

            if form.cleaned_data.get("is_main"):
                main_count += 1

        if main_count > 1:
            raise ValidationError(
                "У товара может быть только одна основная фотография."
            )