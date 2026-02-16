# FixMate - Home Services Platform

A responsive Flask web application for booking home services with a modern UI design using Tailwind CSS. The platform connects users with service providers for various home maintenance needs like cleaning, plumbing, electrical work, and more.

## Features

- **5 Main Pages**: Home, Service Details, Booking, Profile, and Orders
- **Responsive Design**: Mobile-first design (max-w-[430px]) with laptop support (lg:max-w-7xl)
- **User Authentication**: Email/password registration and login
- **Service Management**: Browse, search, and view detailed service information
- **Booking System**: Schedule services with date/time selection and address management
- **User Profiles**: Manage personal information and saved addresses
- **Order Tracking**: View booking history with status filtering
- **Reviews System**: Leave reviews for completed services
- **Supabase Integration**: PostgreSQL database with full CRUD operations

## Tech Stack

- **Backend**: Flask (Python)
- **Database**: Supabase (PostgreSQL)
- **Frontend**: Tailwind CSS, Material Icons
- **Authentication**: Custom email/password with bcrypt
- **Session Management**: Flask-Session

## Project Structure

```
fixmate/
├── app.py                      # Main Flask application
├── config.py                   # Configuration (Supabase credentials)
├── requirements.txt            # Python dependencies
├── database_schema.sql         # Database schema for Supabase
├── seed_data.py               # Script to populate database with sample data
├── .env.example               # Environment variables template
├── static/
│   ├── css/
│   │   └── custom.css         # Custom styles
│   ├── js/
│   │   └── main.js            # Interactive JavaScript
│   └── images/                # Static images
├── templates/
│   ├── base.html              # Base template
│   ├── home.html              # Home page
│   ├── service_detail.html    # Service details page
│   ├── booking.html           # Booking form page
│   ├── profile.html           # User profile page
│   ├── orders.html            # Order history page
│   ├── login.html             # Login page
│   └── register.html          # Registration page
├── models/
│   └── database.py            # Supabase database models
└── routes/
    ├── auth.py                # Authentication routes
    ├── services.py            # Service-related routes
    ├── bookings.py            # Booking routes
    └── profile.py             # User profile routes
```

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set up Supabase

1. Create a free account at [supabase.com](https://supabase.com)
2. Create a new project
3. Go to Settings > API and copy your:
   - Project URL
   - Anon/Public Key
4. Go to SQL Editor and run the `database_schema.sql` file to create tables

### 3. Configure Environment Variables

Create a `.env` file in the project root (copy from `.env.example`):

```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_anon_key
SECRET_KEY=your_random_secret_key_here
```

Generate a secure SECRET_KEY:
```python
import secrets
print(secrets.token_hex(32))
```

### 4. Populate Database with Sample Data

```bash
python seed_data.py
```

This will create:
- 8 service categories
- 12+ services across different categories
- 2 promotional offers

### 5. Run the Application

```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## Database Schema

The platform uses the following main tables:

- **users**: User accounts with authentication
- **addresses**: Saved addresses for users
- **service_categories**: Categories of services (Cleaning, Plumbing, etc.)
- **services**: Individual services with pricing and ratings
- **bookings**: Service bookings with status tracking
- **reviews**: Customer reviews for services
- **promos**: Promotional offers and discounts

See `database_schema.sql` for the complete schema with indexes.

## Usage

### First-Time Users

1. Navigate to `http://localhost:5000`
2. Click "Login" > "Sign up"
3. Create an account with email and password
4. Add your home address in the profile
5. Browse services and make a booking

### Admin/Testing

- You can manually update booking statuses in Supabase dashboard
- Change `is_trending` flag to feature services on the home page
- Activate/deactivate promos via the `promos` table

## Responsive Design

The platform adapts to different screen sizes:

- **Mobile** (< 430px): Vertical layout, bottom navigation, full-width cards
- **Tablet** (430px - 1024px): Medium layout with adjusted spacing
- **Desktop** (> 1024px): Wide layout with 4-column service grids, side-by-side elements

## Key Features Implementation

### Authentication
- Email/password with bcrypt hashing
- Session-based authentication
- Login required decorator for protected routes

### Booking Flow
1. Browse services on home or category pages
2. View service details with reviews
3. Select date/time and address
4. Confirm booking
5. Track in Orders page

### Status Management
Bookings can have the following statuses:
- `pending`: Newly created booking
- `confirmed`: Service provider confirmed
- `completed`: Service finished
- `cancelled`: Booking cancelled by user

## Development

### Adding New Services

You can add services manually via Supabase dashboard or modify `seed_data.py` and re-run it.

### Customizing Design

- Colors: Edit Tailwind config in `templates/base.html`
- Custom styles: Modify `static/css/custom.css`
- Layout: Update templates in `templates/` directory

### Adding New Features

1. Create new route in appropriate `routes/*.py` file
2. Register blueprint in `app.py` if needed
3. Create template in `templates/`
4. Add database models in `models/database.py` if needed

## Troubleshooting

### Common Issues

**Database connection error:**
- Verify `.env` file has correct Supabase credentials
- Check if Supabase project is active

**Import errors:**
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Activate virtual environment if using one

**Template not found:**
- Check template file names match route references
- Verify templates are in `templates/` directory

## License

This project is open source and available under the MIT License.

## Support

For issues or questions:
1. Check the database schema in Supabase
2. Review Flask logs for error messages
3. Verify all environment variables are set correctly

---

Built with ❤️ using Flask, Tailwind CSS, and Supabase
