from django import forms

class ResumeForm(forms.Form):
    profile_image = forms.ImageField(required=False)
    
    name = forms.CharField()
    role = forms.CharField()
    email = forms.EmailField()
    phone = forms.CharField()
    address = forms.CharField()
    website = forms.CharField(required=False)

    summary = forms.CharField(widget=forms.Textarea)

    edu1_degree = forms.CharField()
    edu1_college = forms.CharField()
    edu1_year = forms.CharField()

    edu2_degree = forms.CharField(required=False)
    edu2_college = forms.CharField(required=False)
    edu2_year = forms.CharField(required=False)

    skill1 = forms.CharField()
    skill2 = forms.CharField()
    skill3 = forms.CharField(required=False)
    skill4 = forms.CharField(required=False)

    lang1 = forms.CharField()
    lang2 = forms.CharField(required=False)
    lang3 = forms.CharField(required=False)

    job1_company = forms.CharField()
    job1_role = forms.CharField()
    job1_year = forms.CharField()
    job1_point1 = forms.CharField()
    job1_point2 = forms.CharField()

    job2_company = forms.CharField(required=False)
    job2_role = forms.CharField(required=False)
    job2_year = forms.CharField(required=False)
    job2_point1 = forms.CharField(required=False)
    job2_point2 = forms.CharField(required=False)

    job3_company = forms.CharField(required=False)
    job3_role = forms.CharField(required=False)
    job3_year = forms.CharField(required=False)
    job3_point1 = forms.CharField(required=False)
    job3_point2 = forms.CharField(required=False)