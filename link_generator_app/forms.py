from django import forms

class LinkForm(forms.Form):
    original_url = forms.URLField(
        label="Original URL",
        widget=forms.URLInput(attrs={
            "class": "form-control",
            "placeholder": "https://example.com"
        })
    )

    device_limit = forms.IntegerField(
        min_value=1,
        label="Device Limit",
        widget=forms.NumberInput(attrs={
            "class": "form-control",
            "placeholder": "Enter device limit"
        })
    )
