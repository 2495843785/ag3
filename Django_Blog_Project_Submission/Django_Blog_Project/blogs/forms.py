from django import forms
from .models import BlogPost

class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ["title", "text"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "文章标题"}),
            "text": forms.Textarea(attrs={"rows": 9, "placeholder": "写下你的内容……"}),
        }
