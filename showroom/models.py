from django.db import models
from django.template.defaultfilters import slugify
from django.urls import reverse


class Bike(models.Model):
    class Category(models.TextChoices):
        SPORT = "sport", "Sport"
        CRUISER = "cruiser", "Cruiser"
        ADVENTURE = "adventure", "Adventure"
        STREET = "street", "Street"
        CLASSIC = "classic", "Classic"
        COMMUTER = "commuter", "Commuter"

    class FuelType(models.TextChoices):
        PETROL = "petrol", "Petrol"
        ELECTRIC = "electric", "Electric"
        DIESEL = "diesel", "Diesel"
        CNG = "cng", "CNG"

    title = models.CharField(max_length=140)
    slug = models.SlugField(max_length=155, unique=True, blank=True)
    brand = models.CharField(max_length=80)
    category = models.CharField(max_length=20, choices=Category.choices)
    price = models.PositiveIntegerField(help_text="Price in INR")
    km_driven = models.PositiveIntegerField(help_text="Distance covered in kilometers")
    year = models.PositiveSmallIntegerField()
    engine_capacity = models.PositiveIntegerField(help_text="Engine capacity in CC")
    fuel_type = models.CharField(
        max_length=20,
        choices=FuelType.choices,
        default=FuelType.PETROL,
    )
    color = models.CharField(max_length=40, blank=True)
    ownership = models.PositiveSmallIntegerField(default=1, help_text="1 for first owner, 2 for second owner")
    location = models.CharField(max_length=120, blank=True)
    short_description = models.CharField(max_length=220)
    description = models.TextField()
    image = models.ImageField(upload_to="bikes/", blank=True, null=True)
    image_url = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-is_featured", "-created_at"]

    def __str__(self):
        return f"{self.brand} {self.title}"

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(f"{self.brand}-{self.title}")
            slug = base_slug
            counter = 2
            while Bike.objects.exclude(pk=self.pk).filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("showroom:bike_detail", kwargs={"slug": self.slug})

    @property
    def price_display(self):
        return f"Rs. {self.price:,}"

    @property
    def km_display(self):
        return f"{self.km_driven:,} km"

    @property
    def engine_display(self):
        return f"{self.engine_capacity} cc"

    @property
    def ownership_display(self):
        suffix = "th"
        if self.ownership % 100 not in (11, 12, 13):
            if self.ownership % 10 == 1:
                suffix = "st"
            elif self.ownership % 10 == 2:
                suffix = "nd"
            elif self.ownership % 10 == 3:
                suffix = "rd"
        return f"{self.ownership}{suffix} Owner"
