# GeoDjango Travel Planner

An interactive travel planning app built with GeoDjango, featuring a world map interface and a Kanban-style travel planner.

---

## Requirements

- Python 3.10+
- GDAL, GEOS, and SpatiaLite (for spatial database support)

---

## Setup Instructions

### macOS

1. **Install Homebrew** (if not already installed):
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```

2. **Install geospatial dependencies**:
   ```bash
   brew install gdal geos libspatialite
   ```

3. **Clone the repository and navigate into it**:
   ```bash
   git clone <repo-url>
   cd geodjango
   ```

4. **Create and activate a virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

5. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

6. **Run migrations** to create the SQLite database:
   ```bash
   python manage.py migrate
   ```

7. **Load world border data**:
   ```bash
   python manage.py shell -c "from world import load; load.run()"
   ```

8. **Start the development server**:
   ```bash
   python manage.py runserver
   ```

> **Note:** The settings file is pre-configured with Homebrew library paths for Apple Silicon (`/opt/homebrew/lib/`). If you are on Intel Mac, the libraries may be at `/usr/local/lib/`. In that case, update these lines in `geodjango/settings.py`:
> ```python
> GDAL_LIBRARY_PATH = '/usr/local/lib/libgdal.dylib'
> GEOS_LIBRARY_PATH = '/usr/local/lib/libgeos_c.dylib'
> SPATIALITE_LIBRARY_PATH = '/usr/local/lib/mod_spatialite.dylib'
> ```

---

### Linux (Ubuntu/Debian)

1. **Install system dependencies**:
   ```bash
   sudo apt update
   sudo apt install -y python3 python3-pip python3-venv \
       gdal-bin libgdal-dev libgeos-dev spatialite-bin libsqlite3-mod-spatialite
   ```

2. **Clone the repository and navigate into it**:
   ```bash
   git clone <repo-url>
   cd geodjango
   ```

3. **Create and activate a virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Update library paths in `geodjango/settings.py`** to match the Linux install locations:
   ```python
   GDAL_LIBRARY_PATH = '/usr/lib/libgdal.so'
   GEOS_LIBRARY_PATH = '/usr/lib/libgeos_c.so'
   SPATIALITE_LIBRARY_PATH = '/usr/lib/x86_64-linux-gnu/mod_spatialite.so'
   ```
   > The exact path for `mod_spatialite.so` may vary. Run `find /usr -name "mod_spatialite*" 2>/dev/null` to locate it.

6. **Run migrations** to create the SQLite database:
   ```bash
   python manage.py migrate
   ```

7. **Load world border data**:
   ```bash
   python manage.py shell -c "from world import load; load.run()"
   ```

8. **Start the development server**:
   ```bash
   python manage.py runserver
   ```

---

## Project Structure

```
geodjango/
├── geodjango/          # Project settings, URLs, WSGI/ASGI
├── world/              # WorldBorder model, map views, shapefile data loader
├── travel_planner/     # TravelCard Kanban app
├── manage.py
└── requirements.txt
```

---

## Database

This project uses **SQLite3 with SpatiaLite** for spatial query support. The database file `db.sqlite3` is created locally when you run migrations and is not committed to version control.

To switch back to PostgreSQL/PostGIS, see the commented-out configuration in `geodjango/settings.py`.
