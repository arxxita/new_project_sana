from django.shortcuts import render
from website.forms import PostModelForm
from website.models import Posts
from tours.models import Tour
from django.utils import timezone


# sana
def contact(request):
    if request.method == 'POST':
        form = PostModelForm(request.POST)
        if form.is_valid():
            form.save()
            form = PostModelForm()
    else:
        form = PostModelForm()

    return render(request, 'website/contact.html', {'form': form})


def index(request):
    now = timezone.now()

    tours = Tour.objects.filter(
        is_active=True,
        start_date__gt=now
    ).order_by('start_date')

    cheap_packages = tours.filter(
        package_type=Tour.PackageType.CHEAP
    )

    luxury_packages = tours.filter(
        package_type=Tour.PackageType.LUXURY
    )

    camping_packages = tours.filter(
        package_type=Tour.PackageType.CAMPING
    )

    package_groups = [
        ('cheap', 'Cheap Packages', cheap_packages),
        ('luxury', 'Luxury Packages', luxury_packages),
        ('camping', 'Camping Packages', camping_packages),
    ]

    return render(
        request,
        'website/index.html',
        {
            'tours': tours,
            'package_groups': package_groups,
        }
    )


def about(request):
    return render(request, 'website/about.html')


def test(request):
    if request.method == 'POST':
        form = PostModelForm(request.POST)
        if form.is_valid():
            form.save()
            form = PostModelForm()
    else:
        form = PostModelForm()

    return render(request, 'website/test.html', {'form': form})


def sana(request):
    return render(request, 'website/sana.html')


def test_do(request):
    return render(request, 'website/test_do.html')