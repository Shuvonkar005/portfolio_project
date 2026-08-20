from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(help_text="Short description of the project")
    technology = models.CharField(
        max_length=200,
        help_text="Comma-separated, e.g. 'Python, Django, SQLite'"
    )
    github_link = models.URLField(help_text="Link to the GitHub repository")
    image = models.ImageField(
        upload_to='project_images/',
        blank=True,
        null=True,
        help_text="Optional screenshot/thumbnail (bonus feature)"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']  
    def __str__(self):
        return self.title

    def technology_list(self):
        """Split the comma-separated technology string into a clean list for templates."""
        return [t.strip() for t in self.technology.split(',') if t.strip()]
