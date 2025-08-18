from django import forms
from category.models import Category
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = "__all__"

        def clean_name(self):
            name = self.cleaned_data.get('name')
            if Category.objects.filter(name=name).exists():
                raise forms.ValidationError("A category with this name already exists.")
            return name
