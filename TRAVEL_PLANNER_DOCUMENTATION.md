# Travel Planner Kanban App

## Overview

A Django app that integrates with the GeoDjango world map to create a visual kanban board for travel planning. Users can click countries on an interactive map to create travel cards, then drag and drop them between different planning stages.

## Features

### 1. Interactive Map Integration
- Full Leaflet.js map with OpenStreetMap tiles
- Click any country to add it to your travel planner
- Visual markers show all countries in your planner
- Seamless integration with existing WorldBorder data

### 2. Kanban Board
- Three customizable columns:
  - **Considering** 🤔 - Countries you're thinking about
  - **Want to Travel** ✈️ - Countries you definitely want to visit
  - **Budget Friendly** 💰 - Affordable travel destinations

### 3. Drag and Drop
- Smooth drag-and-drop between columns using SortableJS
- Real-time status updates to the database
- Visual feedback during dragging
- Automatic reordering within columns

### 4. Travel Cards
- Display country name and ISO code
- One-click delete functionality
- Persistent across sessions
- Duplicate prevention

## Technical Implementation

### Models

**TravelCard** (`travel_planner/models.py`)
```python
- user: ForeignKey to User (optional, for multi-user support)
- country: ForeignKey to WorldBorder
- status: CharField with choices (considering, want_to_travel, budget_friendly)
- notes: TextField (optional)
- order: IntegerField for sorting
- created_at, updated_at: Timestamps
```

### API Endpoints

1. **GET `/travel/`** - Main kanban interface
2. **GET `/travel/api/cards/`** - Fetch all cards grouped by status
3. **POST `/travel/api/cards/create/`** - Create a new card
   - Parameters: `country_id`, `status`
4. **POST `/travel/api/cards/update/`** - Update card status/order
   - Parameters: `card_id`, `status`, `order`
5. **DELETE `/travel/api/cards/<id>/delete/`** - Remove a card

### Frontend Architecture

**Split View Design:**
- Left: Interactive world map (50% width)
- Right: Kanban board with three columns (50% width)
- Responsive: Stacks vertically on smaller screens

**Real-time Updates:**
- Cards automatically reload after actions
- Map markers update when cards are added/removed
- Column counts update dynamically

**Drag and Drop:**
- SortableJS library handles all drag interactions
- Groups all columns together for cross-column dragging
- Saves to backend on drop completion

## Usage

### Starting the Application

```bash
cd /path/to/geodjango
python manage.py runserver
```

### Accessing the Interface

Navigate to: **http://localhost:8000/travel/**

### Creating Travel Cards

1. Click on any country on the map
2. The country is automatically added to the "Considering" column
3. An alert confirms the addition
4. A marker appears on the map

### Organizing Your Travel Plans

1. **Move between columns**: Drag any card to a different column
2. **Reorder within column**: Drag cards up/down within the same column
3. **Delete cards**: Click the × button on any card

### Preventing Duplicates

- Each country can only be added once per user
- Attempting to add a duplicate shows a friendly message
- Existing cards can be moved between columns freely

## Database Schema

The app creates one new table: `travel_planner_travelcard`

```sql
CREATE TABLE travel_planner_travelcard (
    id BIGSERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES auth_user(id),
    country_id INTEGER REFERENCES world_worldborder(id),
    status VARCHAR(20),
    notes TEXT,
    order INTEGER,
    created_at TIMESTAMP,
    updated_at TIMESTAMP,
    UNIQUE(user_id, country_id)
);
```

## Files Created

```
travel_planner/
├── __init__.py
├── admin.py                 # Admin interface for TravelCard
├── apps.py                  # App configuration
├── models.py               # TravelCard model
├── views.py                # API endpoints and main view
├── urls.py                 # URL routing
├── migrations/
│   └── 0001_initial.py    # Initial migration
└── templates/
    └── travel_planner/
        └── kanban.html    # Main kanban interface
```

## Configuration Changes

### 1. Settings (`geodjango/settings.py`)
Added `'travel_planner'` to `INSTALLED_APPS`

### 2. URLs (`geodjango/urls.py`)
Added: `path('travel/', include('travel_planner.urls'))`

### 3. World Views (`world/views.py`)
Updated `query_location` to include `country_id` in response

## Dependencies

### Python
- Django 5.2.11
- GeoDjango (django.contrib.gis)
- PostgreSQL with PostGIS

### Frontend
- Leaflet.js 1.9.4 (maps)
- SortableJS 1.15.0 (drag and drop)
- OpenStreetMap tiles

## Future Enhancements

Potential improvements:
1. **User Authentication** - Multi-user support with login
2. **Card Notes** - Add travel notes to each card
3. **Budget Tracking** - Add cost estimates per country
4. **Trip Planning** - Group countries into trips
5. **Date Planning** - Add target travel dates
6. **Photo Gallery** - Attach photos to countries
7. **Sharing** - Share travel plans with friends
8. **Statistics** - Track countries visited vs. planning
9. **Search/Filter** - Search cards by country name
10. **Export** - Export travel plans as PDF/CSV

## Customization

### Adding More Columns

1. Update `TravelCard.STATUS_CHOICES` in `models.py`
2. Add column HTML in `kanban.html`
3. Add corresponding CSS styles
4. Initialize Sortable for new column

### Changing Column Order

Modify the order in the `kanban-board` div in `kanban.html`

### Styling

All styles are embedded in `kanban.html` for easy customization:
- Colors: Update gradient in `.kanban-header`
- Card design: Modify `.travel-card` styles
- Column width: Adjust `.kanban-column` flex properties

## Troubleshooting

### Cards not appearing
- Check browser console for JavaScript errors
- Verify `/travel/api/cards/` endpoint returns data
- Ensure migrations have been run

### Drag and drop not working
- Verify SortableJS CDN is loading
- Check console for JavaScript errors
- Clear browser cache

### Countries not adding
- Verify world border data is loaded
- Check `/world/query/` endpoint is working
- Ensure PostgreSQL/PostGIS is running

### Map not loading
- Verify Leaflet.js CDN is accessible
- Check browser console for errors
- Ensure OpenStreetMap tiles are loading

## Security Notes

- CSRF protection currently disabled for API endpoints (for development)
- No authentication required (single-user mode)
- For production:
  - Enable CSRF protection
  - Add user authentication
  - Implement rate limiting
  - Add input validation

## License

Integrates with existing GeoDjango project licensing.

---

**Created**: 2026-02-14
**Django Version**: 5.2.11  
**GeoDjango Backend**: PostGIS
