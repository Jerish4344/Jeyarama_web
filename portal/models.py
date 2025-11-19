from django.db import models
from django.utils.text import slugify

class Project(models.Model):
    CATEGORY_CHOICES = [
        ('ramachandran', 'Ramachandran'),
        ('jeyachandran', 'Jeyachandran'),
    ]
    
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(blank=True, help_text="Optional description of the project")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    url = models.URLField(help_text="Link to the project")
    icon = models.ImageField(upload_to='project_icons/', blank=True, null=True, help_text="Optional icon for the project")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['category', 'name']
        verbose_name = 'Project'
        verbose_name_plural = 'Projects'
    
    def __str__(self):
        return f"{self.name} ({self.get_category_display()})"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
