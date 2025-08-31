from django import forms


class CommentForm(forms.Form):
    text = forms.CharField(max_length=500, label="Comment", widget=forms.TextInput(
        attrs={
            "style": "width:100%; border-radius: 20px; padding: 10px; margin: 10px;",
            "placeholder": "Comment"
        }
    ))

