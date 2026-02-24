# World Border Explorer - Interactive Map Interface

## Overview

An interactive web-based map interface that allows users to drop pins on a world map and retrieve information about country boundaries and distances to random countries. Built with Django GeoDjango and Leaflet.js.

## Features

### 1. Interactive Map
- Full-screen Leaflet.js map with OpenStreetMap tiles
- Crosshair cursor for precise pin placement
- Responsive design that works on all screen sizes
- Smooth animations and transitions

### 2. Pin Dropping Functionality
- Click anywhere on the map to drop a pin
- Previous pins are automatically removed when a new one is placed
- Pin location is immediately sent to the backend for processing

### 3. Country Detection
- Uses PostGIS spatial queries to determine which country contains the dropped pin
- Queries the `WorldBorder` model with geographic polygon containment
- Handles edge cases (ocean, disputed territories)

### 4. Distance Calculation
- Randomly selects another country from the database
- Calculates great circle distance between pin location and random country
- Displays distance in both kilometers and miles

### 5. Information Display
- Animated slide-in panel showing:
  - **Current Country**: Name, ISO code, population (2005), area
  - **Random Country**: Name of randomly selected country
  - **Distance**: Distance to random country in km and miles
- Error handling with user-friendly messages

## Technical Implementation

### Backend Components

#### 1. Views (`world/views.py`)

**`map_view(request)`**
- Renders the main map interface template
- Simple view that serves the HTML page

**`query_location(request)`**
- API endpoint that processes pin drop requests
- Parameters: `lat` (latitude), `lng` (longitude)
- Returns JSON response with country information and distance

**Query Process:**
```python
1. Convert lat/lng to PostGIS Point geometry
2. Query WorldBorder.objects.filter(mpoly__contains=point)
3. If country found:
   - Select random other country
   - Calculate distance using Point.distance()
   - Convert distance to kilometers (~111 km per degree)
4. Return JSON response with all data
```

#### 2. URL Configuration

**Main URLs (`geodjango/urls.py`)**
```python
urlpatterns = [
    path('admin/', admin.site.urls),
    path('world/', include('world.urls')),
    path('', include('world.urls')),  # Root path
]
```

**World App URLs (`world/urls.py`)**
```python
urlpatterns = [
    path('', views.map_view, name='map'),
    path('query/', views.query_location, name='query_location'),
]
```

### Frontend Components

#### 1. HTML Template (`world/templates/world/map.html`)

**Structure:**
- Header with title and instructions
- Full-screen map container
- Floating info panel (hidden by default)
- Instructions overlay (hides after first click)

**Key Elements:**
- `#map`: Main Leaflet map container
- `#info-panel`: Animated results panel
- `#instructions`: User guidance overlay

#### 2. Styling

**Design Features:**
- Gradient purple header (#667eea to #764ba2)
- Glassmorphic info panel with shadow effects
- Smooth slide-in animations
- Responsive typography
- Color-coded sections for better readability

#### 3. JavaScript Functionality

**Map Initialization:**
```javascript
const map = L.map('map').setView([20, 0], 2);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {...}).addTo(map);
```

**Click Handler:**
1. Capture click coordinates (lat, lng)
2. Remove previous marker if exists
3. Add new marker at clicked location
4. Fetch data from `/world/query/?lat=${lat}&lng=${lng}`
5. Parse JSON response and update info panel
6. Display popup on marker with country name

**Error Handling:**
- Network errors caught and displayed
- Backend errors shown in red error panel
- Handles missing data gracefully

## API Endpoints

### GET `/world/query/`

**Parameters:**
- `lat` (float, required): Latitude coordinate
- `lng` (float, required): Longitude coordinate

**Success Response:**
```json
{
  "success": true,
  "country": "United States",
  "country_code": "USA",
  "population": 298444215,
  "area": 9629091,
  "random_country": "Japan",
  "distance_km": 10847.32
}
```

**Error Response (Ocean/No Country):**
```json
{
  "success": false,
  "message": "Location is not within any country border..."
}
```

**Error Response (Invalid Coordinates):**
```json
{
  "success": false,
  "message": "Invalid coordinates: ..."
}
```

## Database Schema

Uses existing `WorldBorder` model:

```python
class WorldBorder(models.Model):
    name = models.CharField(max_length=50)
    area = models.IntegerField()
    pop2005 = models.IntegerField("pop 2005")
    fips = models.CharField("FIPS Code", max_length=2, null=True)
    iso2 = models.CharField("2 digit ISO", max_length=2)
    iso3 = models.CharField("3 digit ISO", max_length=3)
    un = models.IntegerField("United Nations Code")
    region = models.IntegerField("Region Code")
    subregion = models.IntegerField("Sub-Region code")
    lon = models.FloatField()
    lat = models.FloatField()
    mpoly = models.MultiPolygonField()  # Geographic boundary
```

## Files Created/Modified

### New Files:
1. `world/views.py` - Added map view and query endpoint
2. `world/templates/world/map.html` - Interactive map interface
3. `world/urls.py` - URL routing for world app

### Modified Files:
1. `geodjango/urls.py` - Added world app URLs to main config

## Usage Instructions

### Starting the Server:
```bash
cd /path/to/geodjango
python manage.py runserver
```

### Accessing the Interface:
Open your browser and navigate to:
- http://localhost:8000/
- http://localhost:8000/world/

### Using the Map:
1. Click anywhere on the map
2. Wait for the info panel to appear (usually < 1 second)
3. View country information and distance calculation
4. Click elsewhere to drop a new pin and get new results

## Dependencies

### Python Packages:
- Django (5.2.11)
- django.contrib.gis (GeoDjango)
- PostGIS database backend

### Frontend Libraries:
- Leaflet.js (1.9.4) - Map rendering
- OpenStreetMap tiles - Map data

### System Requirements:
- PostGIS-enabled PostgreSQL database
- GDAL library
- GEOS library

## Technical Notes

### Distance Calculation
- Uses simple great circle distance approximation
- Multiplies degree distance by 111 km (approximate km per degree)
- For more precise calculations, could use `GEOSGeometry.distance()` with proper projections

### Performance Considerations
- Spatial queries use PostGIS indexes on `mpoly` field
- Random country selection could be optimized for large datasets
- Consider caching country list for better performance

### Security Notes
- No authentication required (public interface)
- Input validation prevents SQL injection
- CSRF protection handled by Django middleware
- Rate limiting not implemented (consider for production)

## Future Enhancements

Potential improvements:
1. **Multi-point distances**: Calculate distances to multiple countries
2. **Nearest neighbor**: Find closest country instead of random
3. **Route visualization**: Draw line between points on map
4. **Historical data**: Show country changes over time
5. **Export functionality**: Save results as PDF/CSV
6. **Mobile optimization**: Touch gestures, better responsive design
7. **Search functionality**: Search for countries by name
8. **Statistics dashboard**: Show most clicked countries, average distances
9. **Country comparison**: Compare demographics, size, etc.
10. **3D globe view**: Alternative visualization with globe

## Troubleshooting

### Map not loading:
- Check browser console for JavaScript errors
- Verify Leaflet.js CDN is accessible
- Check network tab for failed requests

### Country not detected:
- Verify WorldBorder data is loaded in database
- Check PostGIS extension is enabled
- Ensure coordinates are valid (lat: -90 to 90, lng: -180 to 180)

### Distance calculation seems wrong:
- Current implementation uses rough approximation
- Consider geographic projection for accurate results
- Check that country center coordinates (lon/lat) are correct

## License & Credits

- Map tiles: © OpenStreetMap contributors
- Leaflet.js: BSD 2-Clause License
- World border data: Natural Earth Data

---

**Created**: 2026-02-13  
**Django Version**: 5.2.11  
**GeoDjango Backend**: PostGIS
