# ResolveLT

A comprehensive land resolution and management system.

## Project Structure

```
resolvelt/
├── backend/                    # FastAPI backend application
│   ├── routes/                # API route definitions
│   ├── services/              # Business logic services
│   ├── models/                # Database models
│   ├── main.py                # Main application entry point
│   ├── .env                   # Environment variables
│   └── requirements.txt       # Python dependencies
├── frontend-officer/          # Officer frontend application
├── frontend-company/          # Company frontend application
├── frontend-admin/            # Admin frontend application
├── model/                     # ML/AI models
├── shapefiles/                # Geographic shapefile data
└── README.md                  # This file
```

## Getting Started

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - Unix/MacOS: `source venv/bin/activate`

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Run the application:
   ```bash
   python main.py
   ```

The API will be available at `http://localhost:8000`

## API Documentation

Once the backend is running, you can access:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Frontend Applications

Each frontend application is a separate project:
- `frontend-officer`: Land officer interface
- `frontend-company`: Company/user interface  
- `frontend-admin`: Administrative interface

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.
