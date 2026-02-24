from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from world.models import WorldBorder
from .models import TravelCard
import json

def kanban_view(request):
    """Render the main kanban interface with map"""
    return render(request, 'travel_planner/kanban.html')

@csrf_exempt
@require_http_methods(["POST"])
def create_card(request):
    """Create a travel card from a selected country"""
    try:
        data = json.loads(request.body)
        country_id = data.get('country_id')
        status = data.get('status', 'considering')
        
        if not country_id:
            return JsonResponse({'success': False, 'message': 'Country ID required'}, status=400)
        
        try:
            country = WorldBorder.objects.get(pk=country_id)
        except WorldBorder.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Country not found'}, status=404)
        
        # For now, cards are created without user (can add authentication later)
        card, created = TravelCard.objects.get_or_create(
            country=country,
            user=None,
            defaults={'status': status}
        )
        
        if not created:
            return JsonResponse({
                'success': False,
                'message': f'{country.name} is already in your travel planner'
            }, status=400)
        
        return JsonResponse({
            'success': True,
            'card': {
                'id': card.id,
                'country_name': card.country.name,
                'country_code': card.country.iso3,
                'status': card.status,
                'created_at': card.created_at.isoformat()
            }
        })
    
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=500)

@csrf_exempt
@require_http_methods(["POST"])
def update_card_status(request):
    """Update the status of a travel card (for drag and drop)"""
    try:
        data = json.loads(request.body)
        card_id = data.get('card_id')
        new_status = data.get('status')
        new_order = data.get('order', 0)
        
        if not card_id or not new_status:
            return JsonResponse({'success': False, 'message': 'Card ID and status required'}, status=400)
        
        try:
            card = TravelCard.objects.get(pk=card_id)
        except TravelCard.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Card not found'}, status=404)
        
        card.status = new_status
        card.order = new_order
        card.save()
        
        return JsonResponse({
            'success': True,
            'card': {
                'id': card.id,
                'status': card.status,
                'order': card.order
            }
        })
    
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=500)

@csrf_exempt
@require_http_methods(["DELETE"])
def delete_card(request, card_id):
    """Delete a travel card"""
    try:
        try:
            card = TravelCard.objects.get(pk=card_id)
        except TravelCard.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Card not found'}, status=404)
        
        card.delete()
        return JsonResponse({'success': True})
    
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=500)

@require_http_methods(["GET"])
def get_cards(request):
    """Get all travel cards grouped by status"""
    cards = TravelCard.objects.all().select_related('country')
    
    cards_by_status = {
        'considering': [],
        'want_to_travel': [],
        'budget_friendly': []
    }
    
    for card in cards:
        cards_by_status[card.status].append({
            'id': card.id,
            'country_name': card.country.name,
            'country_code': card.country.iso3,
            'country_id': card.country.id,
            'status': card.status,
            'order': card.order,
            'notes': card.notes,
            'latitude': card.country.lat,
            'longitude': card.country.lon,
        })
    
    return JsonResponse({'success': True, 'cards': cards_by_status})
