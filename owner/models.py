from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


# -------------------------
# PROFILE
# -------------------------
class Profile(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=150)
    tagline = models.CharField(max_length=255, blank=True)
    about = models.TextField()
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)

    profile_image = models.ImageField(
        upload_to="profile/",
        blank=True,
        null=True
    )
    resume = models.FileField(
        upload_to="resume/",
        blank=True,
        null=True
    )

    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    website_url = models.URLField(blank=True)

    is_visible = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Profile"

    def __str__(self):
        return self.name


# -------------------------
# SKILLS
# -------------------------
class Skill(models.Model):
    CATEGORY_CHOICES = [
        ("language", "Programming Language"),
        ("framework", "Framework"),
        ("database", "Database"),
        ("frontend", "Frontend"),
        ("tool", "Tools"),
        ("other", "Other"),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default="other"
    )
    proficiency = models.PositiveSmallIntegerField(
        default=70,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Enter a value between 0 and 100"
    )
    display_order = models.PositiveIntegerField(default=0)
    is_visible = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "name"]

    def __str__(self):
        return self.name


# -------------------------
# PROJECTS
# -------------------------
class Project(models.Model):
    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    short_description = models.CharField(max_length=255)
    description = models.TextField()

    thumbnail = models.ImageField(
        upload_to="projects/",
        blank=True,
        null=True
    )

    skills = models.ManyToManyField(
        Skill,
        blank=True,
        related_name="projects"
    )

    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)

    is_featured = models.BooleanField(default=False)
    is_visible = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "-created_at"]

    def __str__(self):
        return self.title


# -------------------------
# EXPERIENCE
# -------------------------
class Experience(models.Model):
    role = models.CharField(max_length=150)
    company = models.CharField(max_length=150)
    employment_type = models.CharField(max_length=100, blank=True)

    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)

    description = models.TextField()
    is_current = models.BooleanField(default=False)
    is_visible = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-start_date", "display_order"]

    def __str__(self):
        return f"{self.role} - {self.company}"


# -------------------------
# EDUCATION
# -------------------------
class Education(models.Model):
    qualification = models.CharField(max_length=150)
    institution = models.CharField(max_length=200)
    specialization = models.CharField(max_length=150, blank=True)

    start_year = models.PositiveIntegerField()
    end_year = models.PositiveIntegerField(blank=True, null=True)

    description = models.TextField(blank=True)
    is_visible = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-end_year", "display_order"]

    def __str__(self):
        return f"{self.qualification} - {self.institution}"


# -------------------------
# CERTIFICATIONS
# -------------------------
class Certification(models.Model):
    title = models.CharField(max_length=200)
    organization = models.CharField(max_length=150)

    issue_date = models.DateField(blank=True, null=True)
    credential_id = models.CharField(max_length=150, blank=True)
    credential_url = models.URLField(blank=True)

    certificate_file = models.FileField(
        upload_to="certifications/",
        blank=True,
        null=True
    )

    description = models.TextField(blank=True)
    is_visible = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-issue_date", "display_order"]

    def __str__(self):
        return self.title


# -------------------------
# CONTACT MESSAGES
# -------------------------
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()

    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.subject}"