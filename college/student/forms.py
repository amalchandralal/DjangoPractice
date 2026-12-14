from django import forms


class studentForm(forms.Form):
    name = forms.CharField( max_length=100)
    age = forms.IntegerField()
    email = forms.EmailField()
    department = forms.CharField(max_length=50)
    def clean_age(self):
        age = self.cleaned_data['age']
        if age < 18:
            raise forms.ValidationError("Age should be atleast 18")
        return age