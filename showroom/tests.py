from django.test import TestCase
from django.urls import reverse

from .models import Bike


class BikeModelTests(TestCase):
    def test_slug_is_generated(self):
        bike = Bike.objects.create(
            title="Apache RTR 160 4V",
            brand="TVS",
            category=Bike.Category.STREET,
            price=98000,
            km_driven=12400,
            year=2022,
            engine_capacity=160,
            fuel_type=Bike.FuelType.PETROL,
            short_description="Single-owner street bike in clean condition.",
            description="A sharp and responsive motorcycle suited for daily rides.",
        )

        self.assertTrue(bike.slug.startswith("tvs-apache-rtr-160-4v"))


class PublicViewTests(TestCase):
    def setUp(self):
        self.bike = Bike.objects.create(
            title="Classic 350",
            brand="Royal Enfield",
            category=Bike.Category.CLASSIC,
            price=145000,
            km_driven=18900,
            year=2021,
            engine_capacity=349,
            fuel_type=Bike.FuelType.PETROL,
            short_description="Well-kept retro bike with service history.",
            description="Smooth highway cruiser with timeless styling.",
            is_featured=True,
        )

    def test_collection_page_renders(self):
        response = self.client.get(reverse("showroom:collection"))
        self.assertContains(response, self.bike.title)

    def test_bike_detail_page_renders(self):
        response = self.client.get(self.bike.get_absolute_url())
        self.assertContains(response, self.bike.price_display)

# Create your tests here.
