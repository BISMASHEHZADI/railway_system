from django.shortcuts import render
from django.db.models import Q
from .models import Train, City, Station, Route


def home(request):
    """Home page with search form"""
    cities = City.objects.all().order_by('name')
    return render(request, 'trains/home.html', {'cities': cities})


def search_trains(request):
    """Search trains by city name"""
    query = request.GET.get('city', '')
    trains = []
    search_type = request.GET.get('search_type', 'from')
    
    if query:
        # Search for trains based on city name
        if search_type == 'from':
            # Trains departing from the city
            trains = Train.objects.filter(
                source_station__city__name__icontains=query
            ).select_related('source_station__city', 'destination_station__city')
        elif search_type == 'to':
            # Trains arriving at the city
            trains = Train.objects.filter(
                destination_station__city__name__icontains=query
            ).select_related('source_station__city', 'destination_station__city')
        elif search_type == 'via':
            # Trains passing through the city
            trains = Train.objects.filter(
                routes__station__city__name__icontains=query
            ).distinct().select_related('source_station__city', 'destination_station__city')
        else:
            # All trains (from, to, or via)
            trains = Train.objects.filter(
                Q(source_station__city__name__icontains=query) |
                Q(destination_station__city__name__icontains=query) |
                Q(routes__station__city__name__icontains=query)
            ).distinct().select_related('source_station__city', 'destination_station__city')
    
    context = {
        'trains': trains,
        'query': query,
        'search_type': search_type,
        'cities': City.objects.all().order_by('name')
    }
    
    return render(request, 'trains/search_results.html', context)


def train_detail(request, train_number):
    """Show detailed information about a specific train"""
    try:
        train = Train.objects.select_related(
            'source_station__city', 'destination_station__city'
        ).get(number=train_number)
        
        # Get the complete route
        routes = Route.objects.filter(train=train).select_related(
            'station__city'
        ).order_by('stop_number')
        
        context = {
            'train': train,
            'routes': routes
        }
        
        return render(request, 'trains/train_detail.html', context)
    except Train.DoesNotExist:
        return render(request, 'trains/train_not_found.html', {'train_number': train_number})
