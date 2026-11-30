from django import forms
from datetime import date
from .models import Profile ,Skill , Project ,Experience ,Education, Certification


class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile
        fields = [
            "name",
            "role",
            "tagline",
            "about",
            "email",
            "phone",
            "profile_image",
            "resume",
            "github_url",
            "linkedin_url",
            "website_url",
            "is_visible",
        ]
        
class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = [
            "name",
            "category",
            "proficiency",
            "display_order",
            "is_visible",
        ]
        
class ProjectForm(forms.ModelForm):
    
    skills = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            "placeholder": "Python, Django, SQL, HTML, CSS",
        })
    )

    class Meta:
        model = Project
        fields = [
            "title",
            "slug",
            "short_description",
            "description",
            "thumbnail",
            "skills",
            "github_url",
            "live_url",
            "is_featured",
            "is_visible",
            "display_order",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Display existing skills while editing
        if self.instance and self.instance.pk:
            self.fields["skills"].initial = ", ".join(
                self.instance.skills.values_list("name", flat=True)
            )

    def save(self, commit=True):
        project = super().save(commit=False)

        if commit:
            project.save()

            # Save skills manually
            self.save_skills()

            # Do NOT call self.save_m2m()
            # Skills is a text field in this form,
            # so Django's default M2M saving causes the error.

        return project

    def save_skills(self):
        skill_names = self.cleaned_data.get("skills", "")

        skills_list = [
            skill.strip()
            for skill in skill_names.split(",")
            if skill.strip()
        ]

        skill_objects = []

        for skill_name in skills_list:
            skill, created = Skill.objects.get_or_create(
                name=skill_name,
                defaults={"category": "other"}
            )

            skill_objects.append(skill)

        # Replace the project's existing skills
        self.instance.skills.set(skill_objects)
        
class ExperienceForm(forms.ModelForm):
    class Meta:
        model = Experience
        fields = [
            "role",
            "company",
            "employment_type",
            "start_date",
            "end_date",
            "description",
            "is_current",
            "is_visible",
            "display_order",
        ]

        widgets = {
            "start_date": forms.DateInput(attrs={"type": "date"}),
            "end_date": forms.DateInput(attrs={"type": "date"}),
            "description": forms.Textarea(attrs={"rows": 4}),
        }

    def clean(self):
        cleaned_data = super().clean()

        start_date = cleaned_data.get("start_date")
        end_date = cleaned_data.get("end_date")

        if start_date and end_date and end_date < start_date:
            self.add_error(
                "end_date",
                "End date cannot be earlier than start date."
            )

        return cleaned_data
    
class EducationForm(forms.ModelForm):
    
    class Meta:
        model = Education
        fields = [
            "qualification",
            "institution",
            "specialization",
            "start_year",
            "end_year",
            "description",
            "is_visible",
            "display_order",
        ]

        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        current_year = date.today().year

        year_choices = [("", "Select year")] + [
            (year, str(year))
            for year in range(current_year, 1949, -1)
        ]

        self.fields["start_year"].widget = forms.Select(
            choices=year_choices
        )

        end_year_choices = [("", "Ongoing / Select year")] + [
            (year, str(year))
            for year in range(current_year + 10, 1949, -1)
        ]

        self.fields["end_year"].widget = forms.Select(
            choices=end_year_choices
        )

        self.fields["end_year"].required = False

    def clean(self):
        cleaned_data = super().clean()

        start_year = cleaned_data.get("start_year")
        end_year = cleaned_data.get("end_year")
        current_year = date.today().year

        if start_year:
            if start_year < 1950 or start_year > current_year:
                self.add_error(
                    "start_year",
                    f"Select a valid start year between 1950 and {current_year}."
                )

        if end_year:
            if end_year < 1950 or end_year > current_year + 10:
                self.add_error(
                    "end_year",
                    "Select a valid end year."
                )

        if start_year and end_year and end_year < start_year:
            self.add_error(
                "end_year",
                "End year cannot be earlier than start year."
            )

        return cleaned_data
        
class CertificationForm(forms.ModelForm):
    class Meta:
        model = Certification
        fields = [
            "title",
            "organization",
            "certificate_file",
            "description",
            "is_visible",
            "display_order",
        ]

        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
        }