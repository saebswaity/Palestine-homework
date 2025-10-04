# Palestine Heritage Web App

A comprehensive web application showcasing Palestine's rich history, geography, and cultural heritage through an interactive web interface.

## Project Overview

This project follows a structured development workflow with multiple phases to build a beautiful, educational web application about Palestinian heritage.

## Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML with Tailwind CSS
- **Mapping**: Leaflet.js with OpenStreetMap
- **Deployment**: Local development server

## Current Implementation Status

### ✅ Phase 1: Initial Setup (Completed)
- Project structure created (backend/, frontend/, static/, templates/)
- Python virtual environment setup
- Flask installed and configured
- Basic Flask app with "Hello Palestine!" page
- Tailwind CSS integrated
- Git repository initialized with proper commit history

### ✅ Phase 2: Main Page + History (Completed)
- **Hero Section**: Welcoming header with Palestinian flag colors and fade-in animation
- **Interactive Map**: Leaflet-powered map with 10 clickable city markers
  - Cities: Jerusalem, Gaza City, Hebron, Nablus, Ramallah, Khan Yunis, Rafah, Bethlehem, Jericho, Jabalia
  - Click markers to view detailed city information (population, landmarks, significance)
- **Historical Timeline**: Horizontal timeline with 3 eras
  - Ancient Era (Before 636 CE)
  - Islamic Era (636 CE - 1917 CE)
  - Modern Era (1917 CE - Present)
- **Cultural Carousel**: Interactive carousel with 3 categories
  - Traditional Cuisine (Musakhan, Maqluba, Knafeh, Falafel, Za'atar)
  - Music & Dance (Dabke, Oud, Tabla, Mijwiz)
  - Traditional Dress (Thobe, Tatreez, Hatta, Regional Styles)

## Project Structure

```
palestine-heritage-app/
├── backend/
│   └── app.py                 # Flask application
├── frontend/
│   └── templates/
│       └── index.html         # Main page with all Phase 2 features
├── templates/                 # Legacy templates (to be removed)
├── static/                    # Static files (CSS, JS, images)
├── venv/                      # Python virtual environment
├── .gitignore                 # Git ignore file
├── PRD.md                     # Product Requirements Document
├── README.md                  # This file
└── m.md                       # Original plan document
```

## How to Run

1. **Activate virtual environment**:
   ```bash
   call venv\Scripts\activate
   ```

2. **Run the Flask app**:
   ```bash
   cd backend
   py app.py
   ```

3. **Open in browser**:
   Navigate to `http://127.0.0.1:8653`

## Features

### Interactive Map
- Powered by Leaflet.js and OpenStreetMap
- 10 major Palestinian cities marked
- Click any marker to view detailed information
- City details appear in a card below the map

### Historical Timeline
- Three major historical periods
- Responsive design (stacks on mobile, horizontal on desktop)
- Hover effects and smooth animations

### Cultural Carousel
- Three categories of Palestinian culture
- Smooth slide transitions
- Navigation buttons and dot indicators
- Touch-friendly for mobile devices

### Design Philosophy
- Clean, modern, museum-quality design
- Palestinian flag colors (Red #CE1126, Black #000000, White #FFFFFF, Green #007A3D)
- Fully responsive (mobile-first approach)
- Smooth animations and micro-interactions
- Educational yet engaging content

## Git Workflow

The project follows a specific commit sequence:

1. ✅ **Initial Setup** - Project structure and environment
2. ✅ **Main Page + History** - Core Palestine content with map, timeline, culture
3. 🔄 **Gaza Branch** - Gaza-specific features (separate branch)
4. 🔄 **Palestine & Olive Trees** - Cultural significance content
5. 🔄 **Final Integration** - Merge and polish

## Next Steps (Phase 3)

- Create "gaza" branch
- Implement Gaza Strip specific page
- Add detailed information for Gaza cities
- Merge back to main branch

## Development Principles

- 🏗️ **Clean Architecture**: Organized code structure
- 📝 **Documentation**: Clear comments and meaningful commit messages
- 🔄 **Git Best Practices**: Feature branches and proper workflow
- ♻️ **DRY Principle**: Don't Repeat Yourself
- 🎯 **Single Responsibility**: Each component has one purpose

## Contributing

This project follows Vibe Coding principles for clean, maintainable code.

## License

Educational project for cultural preservation and awareness.