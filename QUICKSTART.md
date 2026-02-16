# FixMate Quick Start Guide

## Prerequisites
- Python 3.8 or higher
- A Supabase account (free tier works fine)
- Basic knowledge of command line

## Step-by-Step Setup

### Step 1: Set up Supabase (5 minutes)

1. Go to https://supabase.com and create a free account
2. Click "New Project"
3. Fill in:
   - Project name: `fixmate` (or any name you like)
   - Database password: Choose a strong password (save it!)
   - Region: Select closest to you
   - Click "Create new project" and wait 2-3 minutes

4. Once ready, go to **Settings** > **API** and copy:
   - Project URL (looks like: `https://xxxxx.supabase.co`)
   - anon/public key (long string starting with `eyJ...`)

5. Go to **SQL Editor** and click **New Query**
6. Open the `database_schema.sql` file from this project
7. Copy ALL the contents and paste into the SQL Editor
8. Click "Run" to create all the tables

### Step 2: Configure the Project (2 minutes)

1. Create a `.env` file in the project folder (copy from `.env.example`):
```bash
# On Windows
copy .env.example .env

# On Mac/Linux
cp .env.example .env
```

2. Open `.env` file and fill in your Supabase credentials:
```env
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your_anon_key_here
SECRET_KEY=your_random_secret_key_here
```

3. Generate a SECRET_KEY by running this in Python:
```python
import secrets
print(secrets.token_hex(32))
```
Copy the output and paste it as your SECRET_KEY in `.env`

### Step 3: Install Dependencies (2 minutes)

```bash
# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 4: Seed Database with Sample Data (1 minute)

```bash
python seed_data.py
```

When prompted, type `yes` and press Enter. This will create:
- 8 service categories
- 12 sample services
- 2 promotional offers

### Step 5: Run the Application

```bash
python app.py
```

You should see:
```
 * Running on http://0.0.0.0:5000
```

### Step 6: Test the Application

1. Open your browser and go to: `http://localhost:5000`
2. Click "Login" → "Sign up"
3. Create an account:
   - Full Name: Your name
   - Email: your@email.com
   - Password: At least 6 characters
4. Click "Create Account"
5. You're now logged in! Browse services and make a booking.

## Testing the Full Flow

### Create a Booking:
1. On home page, click on any service (e.g., "Bathroom Deep Cleaning")
2. Click "Book This Service"
3. If no address is saved, fill in the address form
4. Select date (today or future)
5. Select time from dropdown
6. Add notes (optional)
7. Click "Confirm Booking"
8. You'll be redirected to "My Orders"

### View Your Orders:
1. Click "Orders" in bottom navigation (mobile) or go to Orders page
2. Filter by status (All, Pending, Confirmed, Completed, Cancelled)
3. See your booking with all details

### Update Your Profile:
1. Click "Profile" in navigation
2. Click "Edit Profile" button
3. Update your information
4. Click "Save Changes"

## Troubleshooting

### Error: "ModuleNotFoundError: No module named 'flask'"
**Solution:** Install dependencies:
```bash
pip install -r requirements.txt
```

### Error: "Connection to Supabase failed"
**Solution:** Check your `.env` file:
- SUPABASE_URL should be your project URL
- SUPABASE_KEY should be the anon/public key
- No spaces around the `=` sign

### Error: "No tables found"
**Solution:** Run the database schema in Supabase SQL Editor:
1. Open `database_schema.sql`
2. Copy all contents
3. Paste in Supabase SQL Editor
4. Click "Run"

### Page shows "No services found"
**Solution:** Run the seed script:
```bash
python seed_data.py
```
Type `yes` when prompted.

### Can't login after registration
**Solution:** 
1. Check Supabase dashboard → Authentication → Users
2. Verify your user was created
3. Try logging in again with exact email/password

## Next Steps

### Customize Your Platform:
1. **Add more services:** Edit `seed_data.py` and add more services
2. **Change colors:** Edit Tailwind config in `templates/base.html`
3. **Add images:** Replace placeholder images with real service images
4. **Customize text:** Edit templates to match your business

### Deploy to Production:
1. Use a production WSGI server (Gunicorn, uWSGI)
2. Set up a domain name
3. Configure HTTPS
4. Use environment variables for production credentials

## Support

If you encounter any issues:
1. Check the README.md for detailed documentation
2. Verify all environment variables in `.env`
3. Check Flask logs in the terminal for error messages
4. Review Supabase dashboard for database issues

---

Happy coding! 🚀
