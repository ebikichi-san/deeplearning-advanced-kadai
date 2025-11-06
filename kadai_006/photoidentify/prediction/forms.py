from django import forms

class ImageUploadForm(forms.Form):
    image = forms.ImageField(
        label='画像ファイル',
        widget=forms.ClearableFileInput(attrs={'accept':'image/*','id':'imageInput'})
    )
