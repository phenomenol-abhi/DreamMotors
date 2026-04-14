from urllib.parse import urlencode

from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import Bike


PRICE_FILTERS = [
    ("", "All Prices"),
    ("under-100k", "Under Rs. 1,00,000"),
    ("100k-150k", "Rs. 1,00,000 - Rs. 1,50,000"),
    ("150k-200k", "Rs. 1,50,000 - Rs. 2,00,000"),
    ("above-200k", "Above Rs. 2,00,000"),
]


def collection_url(q="", category="", price=""):
    params = {}
    if q:
        params["q"] = q
    if category:
        params["category"] = category
    if price:
        params["price"] = price

    if not params:
        return "/collection/"

    return f"/collection/?{urlencode(params)}"


def apply_price_filter(queryset, price_value):
    if price_value == "under-100k":
        return queryset.filter(price__lt=100000)
    if price_value == "100k-150k":
        return queryset.filter(price__gte=100000, price__lte=150000)
    if price_value == "150k-200k":
        return queryset.filter(price__gte=150000, price__lte=200000)
    if price_value == "above-200k":
        return queryset.filter(price__gt=200000)
    return queryset


def home(request):
    public_bikes = Bike.objects.filter(is_published=True)
    featured_bikes = list(public_bikes.filter(is_featured=True)[:3])
    if len(featured_bikes) < 3:
        existing_ids = [bike.id for bike in featured_bikes]
        featured_bikes.extend(public_bikes.exclude(id__in=existing_ids)[: 3 - len(featured_bikes)])

    context = {
        "page_name": "home",
        "featured_bikes": featured_bikes,
        "inventory_count": public_bikes.count(),
        "category_count": public_bikes.values("category").distinct().count(),
    }
    return render(request, "showroom/home.html", context)


def collection(request):
    q = request.GET.get("q", "").strip()
    category = request.GET.get("category", "").strip()
    price = request.GET.get("price", "").strip()

    bikes = Bike.objects.filter(is_published=True)
    if q:
        bikes = bikes.filter(
            Q(title__icontains=q)
            | Q(brand__icontains=q)
            | Q(short_description__icontains=q)
            | Q(location__icontains=q)
        )
    if category in dict(Bike.Category.choices):
        bikes = bikes.filter(category=category)
    else:
        category = ""
    bikes = apply_price_filter(bikes, price)

    context = {
        "page_name": "collection",
        "bikes": bikes,
        "query": q,
        "selected_category": category,
        "selected_price": price,
        "category_links": [
            {
                "label": "All",
                "value": "",
                "selected": category == "",
                "url": collection_url(q=q, category="", price=price),
            },
            *[
                {
                    "label": label,
                    "value": value,
                    "selected": category == value,
                    "url": collection_url(q=q, category=value, price=price),
                }
                for value, label in Bike.Category.choices
            ],
        ],
        "price_options": [{"value": value, "label": label} for value, label in PRICE_FILTERS],
        "results_count": bikes.count(),
    }
    return render(request, "showroom/collection.html", context)


def bike_detail(request, slug):
    bike = get_object_or_404(Bike, slug=slug, is_published=True)
    related_bikes = Bike.objects.filter(is_published=True, category=bike.category).exclude(pk=bike.pk)[:3]
    context = {
        "page_name": "collection",
        "bike": bike,
        "related_bikes": related_bikes,
    }
    return render(request, "showroom/bike_detail.html", context)


def about(request):
    public_bikes = Bike.objects.filter(is_published=True)
    context = {
        "page_name": "about",
        "inventory_count": public_bikes.count(),
        "featured_count": public_bikes.filter(is_featured=True).count(),
    }
    return render(request, "showroom/about.html", context)
