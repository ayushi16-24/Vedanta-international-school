from django.db import models


class Program(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField()
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.name


class NewsEvent(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    summary = models.CharField(max_length=300)
    body = models.TextField()
    image = models.ImageField(upload_to="news/", blank=True)
    published_on = models.DateField()
    is_event = models.BooleanField("Is an upcoming event", default=False)
    event_date = models.DateField(blank=True, null=True)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["-published_on"]
        verbose_name_plural = "news and events"

    def __str__(self):
        return self.title


class AdmissionEnquiry(models.Model):
    CLASS_CHOICES = [
        ("Pre-Primary", "Pre-Primary"),
        ("Primary", "Primary"),
        ("Middle School", "Middle School"),
        ("Secondary", "Secondary"),
        ("Senior Secondary", "Senior Secondary"),
    ]

    student_name = models.CharField(max_length=120)
    parent_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    class_applying_for = models.CharField(max_length=40, choices=CLASS_CHOICES)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.student_name} ({self.class_applying_for})"


class ContactEnquiry(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "contact enquiries"

    def __str__(self):
        return f"{self.name}: {self.subject}"


class GalleryImage(models.Model):
    CATEGORY_CHOICES = [
        ("Campus", "Campus"),
        ("Classrooms", "Classrooms"),
        ("Sports", "Sports"),
        ("Events", "Events"),
        ("Celebrations", "Celebrations"),
        ("Activities", "Activities"),
    ]

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    image = models.ImageField(upload_to="gallery/")
    is_published = models.BooleanField(default=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "-id"]

    def __str__(self):
        return self.title


class Statistic(models.Model):
    label = models.CharField(max_length=120)
    value = models.PositiveIntegerField()
    suffix = models.CharField(max_length=10, blank=True, help_text="For example + or %")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "statistics"

    def __str__(self):
        return self.label


class DisclosureDocument(models.Model):
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to="disclosure/")
    published_on = models.DateField()
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["-published_on"]

    def __str__(self):
        return self.title


class FacultyMember(models.Model):
    CATEGORY_CHOICES = [("Leadership", "Leadership"), ("Faculty", "Faculty")]

    name = models.CharField(max_length=120)
    designation = models.CharField(max_length=120)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    qualifications = models.CharField(max_length=200, blank=True)
    experience = models.CharField(max_length=200, blank=True)
    photo = models.ImageField(upload_to="faculty/", blank=True)
    order = models.PositiveSmallIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name


class Testimonial(models.Model):
    RELATION_CHOICES = [("Parent", "Parent"), ("Student", "Student"), ("Alumni", "Alumni")]

    author_name = models.CharField(max_length=120)
    relation = models.CharField(max_length=20, choices=RELATION_CHOICES)
    quote = models.TextField()
    is_published = models.BooleanField(default=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.author_name


class SiteSettings(models.Model):
    hero_heading = models.CharField(max_length=200, default="Where Curiosity Meets Excellence.")
    hero_text = models.TextField(
        default="At Vadanta International School, we nurture curiosity, encourage innovation, "
                "and empower students to become confident, responsible global citizens."
    )
    hero_image = models.ImageField(upload_to="site/", blank=True, help_text="Full-width campus photo for the hero.")
    address = models.TextField(blank=True, help_text="Leave blank until confirmed.")
    phone = models.CharField(max_length=40, blank=True)
    email = models.EmailField(blank=True)

    class Meta:
        verbose_name_plural = "site settings"

    def __str__(self):
        return "Site settings"

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj
