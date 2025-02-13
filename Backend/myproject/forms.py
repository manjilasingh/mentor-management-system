from django import forms

class InterestForm(forms.Form):
    # name = forms.CharField(max_length=100)
    # email = forms.EmailField()
    #form_date = models.DateField()
    cwid = forms.CharField(max_length=8)
    preferredName = forms.CharField(max_length=1000)
    #email = forms.EmailField()
    email = forms.CharField(max_length=255)
    #primaryMajor = forms.ChoiceField()
    primaryMajor = forms.CharField(max_length=1000)
    minor = forms.CharField(max_length=1000)
    # about = forms.TextInput()
    about = forms.CharField(max_length=10000)
    #interests = forms.MultipleChoiceField()
    interests = forms.CharField(max_length=10000)