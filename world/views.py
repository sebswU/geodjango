from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.gis.geos import Point
from django.contrib.gis.measure import D
from .models import WorldBorder
import random

def map_view(request):
    """Render the interactive map page"""
    return render(request, 'world/map.html')

def query_location(request):
    """API endpoint to query location and find country + distance to random country"""
    if request.method == 'GET':
        try:
            lat = float(request.GET.get('lat'))
            lng = float(request.GET.get('lng'))
            
            # Create point from coordinates
            point = Point(lng, lat, srid=4326)
            
            # Find which country contains this point
            country = WorldBorder.objects.filter(mpoly__contains=point).first()
            
            if country:
                # Get a random country that's not the current one
                other_countries = WorldBorder.objects.exclude(id=country.id)
                count = other_countries.count()
                
                if count > 0:
                    random_country = other_countries[random.randint(0, count - 1)]
                    
                    # Calculate distance from point to random country's center
                    random_country_point = Point(random_country.lon, random_country.lat, srid=4326)
                    distance_km = point.distance(random_country_point) * 111  # Rough conversion to km
                    
                    return JsonResponse({
                        'success': True,
                        'country': country.name,
                        'country_id': country.id,
                        'country_code': country.iso3,
                        'population': country.pop2005,
                        'area': country.area,
                        'random_country': random_country.name,
                        'distance_km': round(distance_km, 2)
                    })
                else:
                    return JsonResponse({
                        'success': True,
                        'country': country.name,
                        'country_id': country.id,
                        'country_code': country.iso3,
                        'message': 'No other countries available for comparison'
                    })
            else:
                return JsonResponse({
                    'success': False,
                    'message': 'Location is not within any country border (possibly in ocean or disputed territory)'
                })
                
        except (TypeError, ValueError) as e:
            return JsonResponse({
                'success': False,
                'message': f'Invalid coordinates: {str(e)}'
            }, status=400)
    
    return JsonResponse({'success': False, 'message': 'Method not allowed'}, status=405)
