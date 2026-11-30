from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from django.shortcuts import render , redirect ,get_object_or_404
from .forms import ProfileForm,SkillForm ,ProjectForm , ExperienceForm ,EducationForm ,CertificationForm 
from .models import (
    Profile,
    Skill,
    Project,
    Experience,
    Education,
    Certification,
    ContactMessage,
)


class OwnerLoginView(LoginView):
    template_name = "login.html"
    redirect_authenticated_user = False

    def get_success_url(self):
        return reverse_lazy("owner:dashboard")


class OwnerLogoutView(LogoutView):
    next_page = reverse_lazy("owner:login")


@login_required(login_url="owner:login")
def dashboard(request):

    context = {
        "total_projects": Project.objects.count(),
        "total_skills": Skill.objects.count(),
        "total_experience": Experience.objects.count(),
        "total_education": Education.objects.count(),
        "total_certifications": Certification.objects.count(),
        "unread_messages": ContactMessage.objects.filter(is_read=False).count(),
    }

    return render(request, "dashboard.html", context)

@login_required(login_url="owner:login")
def manage_profile(request):

    profile = Profile.objects.first()

    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)

        if form.is_valid():
            form.save()
            return render(request, "profile.html", {
                "form": form,
                "success": True
            })

    else:
        form = ProfileForm(instance=profile)

    return render(request, "profile.html", {
        "form": form
    })
    

@login_required(login_url="owner:login")
def skill_list(request):
    skills = Skill.objects.all()
    editing_skill = None

    # EDIT: Load the selected skill
    edit_id = request.GET.get("edit")

    if edit_id:
        editing_skill = get_object_or_404(Skill, pk=edit_id)

    # POST actions
    if request.method == "POST":
        action = request.POST.get("action")

        # DELETE
        if action == "delete":
            skill_id = request.POST.get("skill_id")
            skill = get_object_or_404(Skill, pk=skill_id)
            skill.delete()
            return redirect("owner:skill_list")

        # ADD / UPDATE
        if action == "save":
            skill_id = request.POST.get("skill_id")

            if skill_id:
                editing_skill = get_object_or_404(Skill, pk=skill_id)
                form = SkillForm(request.POST, instance=editing_skill)
            else:
                form = SkillForm(request.POST)

            if form.is_valid():
                form.save()
                return redirect("owner:skill_list")

        else:
            form = SkillForm()

    else:
        if editing_skill:
            form = SkillForm(instance=editing_skill)
        else:
            form = SkillForm()

    return render(request, "skill_list.html", {
        "skills": skills,
        "form": form,
        "editing_skill": editing_skill,
    })

@login_required(login_url="owner:login")
def project_list(request):
    projects = Project.objects.all()
    editing_project = None
    form = ProjectForm()

    edit_id = request.GET.get("edit")

    if edit_id and edit_id.isdigit():
        editing_project = get_object_or_404(Project, pk=edit_id)
        form = ProjectForm(instance=editing_project)

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "delete":
            project_id = request.POST.get("project_id")

            if project_id and project_id.isdigit():
                project = get_object_or_404(Project, pk=project_id)
                project.delete()

            return redirect("owner:project_list")

        elif action == "save":
            project_id = request.POST.get("project_id", "")

            # DEBUG
            print("POST DATA:", request.POST)
            print("PROJECT ID:", repr(project_id))

            if project_id:
                if not project_id.isdigit():
                    print("INVALID PROJECT ID RECEIVED!")
                    return redirect("owner:project_list")

                editing_project = get_object_or_404(Project, pk=project_id)

                form = ProjectForm(
                    request.POST,
                    request.FILES,
                    instance=editing_project
                )
            else:
                form = ProjectForm(request.POST, request.FILES)

            if form.is_valid():
                form.save()
                return redirect("owner:project_list")

    return render(request, "project_list.html", {
        "projects": projects,
        "form": form,
        "editing_project": editing_project,
    })
    
@login_required(login_url="owner:login")
def experience_list(request):
    experiences = Experience.objects.all()
    editing_experience = None

    edit_id = request.GET.get("edit")
    if edit_id:
        editing_experience = get_object_or_404(Experience, pk=edit_id)

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "delete":
            experience_id = request.POST.get("experience_id")
            experience = get_object_or_404(Experience, pk=experience_id)
            experience.delete()
            return redirect("owner:experience_list")

        if action == "save":
            experience_id = request.POST.get("experience_id")

            if experience_id:
                editing_experience = get_object_or_404(
                    Experience, pk=experience_id
                )
                form = ExperienceForm(
                    request.POST,
                    instance=editing_experience
                )
            else:
                form = ExperienceForm(request.POST)

            if form.is_valid():
                form.save()
                return redirect("owner:experience_list")
        else:
            form = ExperienceForm()
    else:
        if editing_experience:
            form = ExperienceForm(instance=editing_experience)
        else:
            form = ExperienceForm()

    return render(request, "experience_list.html", {
        "experiences": experiences,
        "form": form,
        "editing_experience": editing_experience,
    })
    
    
@login_required(login_url="owner:login")
def education_list(request):
    educations = Education.objects.all()
    editing_education = None

    edit_id = request.GET.get("edit")
    if edit_id:
        editing_education = get_object_or_404(Education, pk=edit_id)

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "delete":
            education_id = request.POST.get("education_id")
            education = get_object_or_404(Education, pk=education_id)
            education.delete()
            return redirect("owner:education_list")

        if action == "save":
            education_id = request.POST.get("education_id")

            if education_id:
                editing_education = get_object_or_404(
                    Education, pk=education_id
                )
                form = EducationForm(
                    request.POST,
                    instance=editing_education
                )
            else:
                form = EducationForm(request.POST)

            if form.is_valid():
                form.save()
                return redirect("owner:education_list")
        else:
            form = EducationForm()
    else:
        if editing_education:
            form = EducationForm(instance=editing_education)
        else:
            form = EducationForm()

    return render(request, "education_list.html", {
        "educations": educations,
        "form": form,
        "editing_education": editing_education,
    })
    
    
    
@login_required(login_url="owner:login")
def certification_list(request):
    certifications = Certification.objects.all()
    editing_certification = None

    edit_id = request.GET.get("edit")
    if edit_id:
        editing_certification = get_object_or_404(
            Certification, pk=edit_id
        )

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "delete":
            certification_id = request.POST.get("certification_id")
            certification = get_object_or_404(
                Certification, pk=certification_id
            )
            certification.delete()
            return redirect("owner:certification_list")

        if action == "save":
            certification_id = request.POST.get("certification_id")

            if certification_id:
                editing_certification = get_object_or_404(
                    Certification, pk=certification_id
                )
                form = CertificationForm(
                    request.POST,
                    request.FILES,
                    instance=editing_certification
                )
            else:
                form = CertificationForm(request.POST, request.FILES)

            if form.is_valid():
                form.save()
                return redirect("owner:certification_list")
        else:
            form = CertificationForm()
    else:
        if editing_certification:
            form = CertificationForm(instance=editing_certification)
        else:
            form = CertificationForm()

    return render(request, "certification_list.html", {
        "certifications": certifications,
        "form": form,
        "editing_certification": editing_certification,
    })
    

@login_required(login_url="owner:login")
def message_list(request):
    messages = ContactMessage.objects.all().order_by("-created_at")

    if request.method == "POST":
        action = request.POST.get("action")
        message_id = request.POST.get("message_id")

        message = get_object_or_404(ContactMessage, pk=message_id)

        if action == "toggle_read":
            message.is_read = not message.is_read
            message.save(update_fields=["is_read"])

        elif action == "delete":
            message.delete()

        return redirect("owner:message_list")

    return render(request, "message_list.html", {
        "messages": messages,
    })
