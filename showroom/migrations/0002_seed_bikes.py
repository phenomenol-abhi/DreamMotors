from django.db import migrations


def seed_bikes(apps, schema_editor):
    Bike = apps.get_model("showroom", "Bike")

    bikes = [
        {
            "brand": "TVS",
            "title": "Apache RTR 160 4V",
            "slug": "tvs-apache-rtr-160-4v",
            "category": "street",
            "price": 98000,
            "km_driven": 12400,
            "year": 2022,
            "engine_capacity": 160,
            "fuel_type": "petrol",
            "color": "Racing Red",
            "ownership": 1,
            "location": "Prayagraj",
            "short_description": "Single-owner street bike with sharp styling and strong city performance.",
            "description": "Well-kept Apache RTR 160 4V with smooth engine response, healthy tyres, and service-friendly running costs for daily riders.",
            "image_url": "https://images.unsplash.com/photo-1571008887538-b36bb32f4571?w=1200&q=80",
            "is_featured": True,
            "is_published": True,
        },
        {
            "brand": "Royal Enfield",
            "title": "Classic 350",
            "slug": "royal-enfield-classic-350",
            "category": "classic",
            "price": 145000,
            "km_driven": 18900,
            "year": 2021,
            "engine_capacity": 349,
            "fuel_type": "petrol",
            "color": "Halcyon Black",
            "ownership": 1,
            "location": "Prayagraj",
            "short_description": "Retro cruiser with clean papers, stock setup, and comfortable highway manners.",
            "description": "Classic 350 in tidy condition with a strong low-end pull, stable highway feel, and a premium road presence suited to weekend rides.",
            "image_url": "https://images.unsplash.com/photo-1558980394-4c7c9299fe96?w=1200&q=80",
            "is_featured": True,
            "is_published": True,
        },
        {
            "brand": "Bajaj",
            "title": "Pulsar NS200",
            "slug": "bajaj-pulsar-ns200",
            "category": "sport",
            "price": 112000,
            "km_driven": 15600,
            "year": 2022,
            "engine_capacity": 200,
            "fuel_type": "petrol",
            "color": "Burnt Red",
            "ownership": 1,
            "location": "Prayagraj",
            "short_description": "Naked sport bike with strong mid-range, responsive handling, and road presence.",
            "description": "A balanced NS200 for riders who want everyday usability with a sporty stance, planted chassis, and punchy acceleration.",
            "image_url": "https://images.unsplash.com/photo-1568772585407-9361f9bf3a87?w=1200&q=80",
            "is_featured": False,
            "is_published": True,
        },
        {
            "brand": "Yamaha",
            "title": "FZ-S FI V3",
            "slug": "yamaha-fzs-fi-v3",
            "category": "commuter",
            "price": 89000,
            "km_driven": 20500,
            "year": 2021,
            "engine_capacity": 149,
            "fuel_type": "petrol",
            "color": "Matte Blue",
            "ownership": 1,
            "location": "Naini, Prayagraj",
            "short_description": "Comfortable commuter with refined engine, low maintenance, and practical mileage.",
            "description": "Reliable FZ-S FI V3 suited for office runs and daily traffic, with a relaxed seating posture and mature styling.",
            "image_url": "https://images.unsplash.com/photo-1558618666-fcd25c85f82e?w=1200&q=80",
            "is_featured": False,
            "is_published": True,
        },
        {
            "brand": "KTM",
            "title": "Duke 250",
            "slug": "ktm-duke-250",
            "category": "sport",
            "price": 178000,
            "km_driven": 9800,
            "year": 2023,
            "engine_capacity": 250,
            "fuel_type": "petrol",
            "color": "Electronic Orange",
            "ownership": 1,
            "location": "Civil Lines, Prayagraj",
            "short_description": "Low-kilometer performance street machine with quick throttle response and premium hardware.",
            "description": "Duke 250 in excellent shape, ideal for buyers looking for a sharp chassis, lively performance, and standout styling.",
            "image_url": "https://images.unsplash.com/photo-1609630875171-b1321377ee65?w=1200&q=80",
            "is_featured": True,
            "is_published": True,
        },
        {
            "brand": "Hero",
            "title": "XPulse 200 4V",
            "slug": "hero-xpulse-200-4v",
            "category": "adventure",
            "price": 128000,
            "km_driven": 14300,
            "year": 2022,
            "engine_capacity": 200,
            "fuel_type": "petrol",
            "color": "Trail Blue",
            "ownership": 1,
            "location": "Prayagraj",
            "short_description": "Adventure-ready motorcycle with upright comfort, touring ability, and rough-road confidence.",
            "description": "XPulse 200 4V for riders who want a versatile machine for city streets, weekend escapes, and occasional off-road trails.",
            "image_url": "https://images.unsplash.com/photo-1449426468159-d96dbf08f19f?w=1200&q=80",
            "is_featured": False,
            "is_published": True,
        },
        {
            "brand": "Honda",
            "title": "Hornet 2.0",
            "slug": "honda-hornet-20",
            "category": "street",
            "price": 102000,
            "km_driven": 11000,
            "year": 2023,
            "engine_capacity": 184,
            "fuel_type": "petrol",
            "color": "Pearl Igneous Black",
            "ownership": 1,
            "location": "Prayagraj",
            "short_description": "Fresh-looking premium commuter with refined engine and sporty ergonomics.",
            "description": "Hornet 2.0 with clean cosmetics, quick handling, and a practical balance between daily comfort and weekend fun.",
            "image_url": "https://images.unsplash.com/photo-1558981806-ec527fa84c39?w=1200&q=80",
            "is_featured": False,
            "is_published": True,
        },
    ]

    for bike_data in bikes:
        Bike.objects.update_or_create(slug=bike_data["slug"], defaults=bike_data)


def unseed_bikes(apps, schema_editor):
    Bike = apps.get_model("showroom", "Bike")
    Bike.objects.filter(
        slug__in=[
            "tvs-apache-rtr-160-4v",
            "royal-enfield-classic-350",
            "bajaj-pulsar-ns200",
            "yamaha-fzs-fi-v3",
            "ktm-duke-250",
            "hero-xpulse-200-4v",
            "honda-hornet-20",
        ]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("showroom", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_bikes, unseed_bikes),
    ]
