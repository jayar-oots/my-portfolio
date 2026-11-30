from django.shortcuts import render, get_object_or_404 , redirect

from owner.models import (
    Profile,
    Skill,
    Project,
    Experience,
    Education,
    Certification,
    ContactMessage,
)


def home(request):
    
    profile = Profile.objects.filter(is_visible=True).first()

    manual_skills = Skill.objects.filter(is_visible=True)

    projects = Project.objects.filter(
        is_visible=True
    ).prefetch_related("skills")

    # Collect skills from projects
    project_skills = []

    for project in projects:
        for skill in project.skills.all():
            project_skills.append(skill)

    # Combine manual + project skills and remove duplicates
    unique_skills = {}

    for skill in manual_skills:
        unique_skills[skill.id] = skill

    for skill in project_skills:
        unique_skills[skill.id] = skill

    skills = list(unique_skills.values())

    experiences = Experience.objects.filter(is_visible=True)

    educations = Education.objects.filter(is_visible=True)

    certifications = Certification.objects.filter(is_visible=True)

    context = {
        "profile": profile,
        "skills": skills,
        "projects": projects,
        "experiences": experiences,
        "educations": educations,
        "certifications": certifications,
    }

    return render(request, "home.html", context)

# =========================
# PROJECT DETAIL PAGE
# =========================

def project_detail(request, slug):
    project = get_object_or_404(
        Project.objects.filter(is_visible=True).prefetch_related("skills"),
        slug=slug,
    )

    profile = Profile.objects.filter(is_visible=True).first()

    context = {
        "project": project,
        "profile": profile,
    }

    return render(request, "project_detail.html", context)

# =========================
# CONTACT MESSAGE SUBMISSION
# =========================

def send_message(request):

    if request.method == "POST":

        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        subject = request.POST.get("subject", "").strip()
        message = request.POST.get("message", "").strip()

        if name and email and subject and message:

            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message,
            )

            return redirect("/?message_sent=1#contact")

    return redirect("/#contact")