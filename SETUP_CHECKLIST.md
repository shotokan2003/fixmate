# ✅ FixMate Setup Checklist

Follow this checklist to get your FixMate platform up and running!

## 📋 Pre-Setup

- [ ] Python 3.8+ installed
- [ ] Text editor/IDE ready (VS Code, PyCharm, etc.)
- [ ] Web browser installed
- [ ] Internet connection available

## 🔧 Supabase Setup (10 minutes)

- [ ] Go to https://supabase.com
- [ ] Create free account / Login
- [ ] Click "New Project"
- [ ] Fill in project details:
  - [ ] Project name: `fixmate`
  - [ ] Database password: (save it!)
  - [ ] Region: (closest to you)
- [ ] Wait for project to initialize (2-3 minutes)
- [ ] Navigate to Settings → API
- [ ] Copy Project URL
- [ ] Copy anon/public key
- [ ] Open SQL Editor
- [ ] Create new query
- [ ] Copy contents from `database_schema.sql`
- [ ] Paste and Run query
- [ ] Verify tables created (check Table Editor)

## ⚙️ Environment Configuration (5 minutes)

- [ ] Create `.env` file from `.env.example`
  ```bash
  # Windows:
  copy .env.example .env
  
  # Mac/Linux:
  cp .env.example .env
  ```
- [ ] Open `.env` file
- [ ] Add your Supabase URL
- [ ] Add your Supabase anon key
- [ ] Generate SECRET_KEY:
  ```python
  import secrets
  print(secrets.token_hex(32))
  ```
- [ ] Add SECRET_KEY to `.env`
- [ ] Save `.env` file

## 📦 Dependencies Installation (3 minutes)

- [ ] Open terminal in project folder
- [ ] Create virtual environment (recommended):
  ```bash
  python -m venv venv
  ```
- [ ] Activate virtual environment:
  - [ ] Windows: `venv\Scripts\activate`
  - [ ] Mac/Linux: `source venv/bin/activate`
- [ ] Install dependencies:
  ```bash
  pip install -r requirements.txt
  ```
- [ ] Wait for installation to complete
- [ ] Verify no errors

## 🌱 Database Seeding (2 minutes)

- [ ] Run seed script:
  ```bash
  python seed_data.py
  ```
- [ ] Type `yes` when prompted
- [ ] Wait for completion
- [ ] Verify success messages:
  - [ ] ✓ Inserted 8 service categories
  - [ ] ✓ Inserted 12 services
  - [ ] ✓ Inserted 2 promotional offers
- [ ] Check Supabase dashboard to confirm data

## 🚀 Application Launch

- [ ] Run Flask app:
  ```bash
  python app.py
  ```
- [ ] Look for success message:
  ```
  * Running on http://0.0.0.0:5000
  ```
- [ ] Open browser
- [ ] Navigate to `http://localhost:5000`
- [ ] Verify home page loads

## 🧪 Testing (10 minutes)

### Registration & Login
- [ ] Click "Login" button
- [ ] Click "Sign up" link
- [ ] Fill registration form:
  - [ ] Full name
  - [ ] Email
  - [ ] Phone (optional)
  - [ ] Password (6+ chars)
  - [ ] Confirm password
- [ ] Click "Create Account"
- [ ] Verify redirect to home page
- [ ] Verify logged in (profile icon visible)

### Profile Setup
- [ ] Click profile icon/Profile link
- [ ] Click "Edit Profile"
- [ ] Update information
- [ ] Click "Save Changes"
- [ ] Verify success message
- [ ] Click "Add New" address
- [ ] Fill address form:
  - [ ] Label (e.g., "Home")
  - [ ] Address line
  - [ ] City
  - [ ] ZIP code
  - [ ] Set as default
- [ ] Click "Save Address"
- [ ] Verify address appears in list

### Browse Services
- [ ] Go back to Home
- [ ] Scroll to "What do you need?" section
- [ ] Click a category (e.g., "Cleaning")
- [ ] Verify services load
- [ ] Click a service card
- [ ] Verify service details page loads
- [ ] Check:
  - [ ] Service image
  - [ ] Name and description
  - [ ] Price
  - [ ] Rating
  - [ ] Reviews section

### Create Booking
- [ ] On service detail page, click "Book This Service"
- [ ] Verify booking page loads
- [ ] Service summary visible
- [ ] Select address (or verify address auto-selected)
- [ ] Select date (today or future)
- [ ] Select time from dropdown
- [ ] Add special instructions (optional)
- [ ] Verify price summary
- [ ] Click "Confirm Booking"
- [ ] Verify redirect to Orders page
- [ ] Verify booking appears with "PENDING" status

### View Orders
- [ ] On Orders page, verify booking listed
- [ ] Check booking details:
  - [ ] Service name
  - [ ] Date and time
  - [ ] Address
  - [ ] Price
  - [ ] Status badge
- [ ] Click status filters
- [ ] Verify filtering works:
  - [ ] All
  - [ ] Pending
  - [ ] Confirmed
  - [ ] Completed
  - [ ] Cancelled

### Search Functionality
- [ ] Go to Home page
- [ ] Click search bar
- [ ] Type service name (e.g., "cleaning")
- [ ] Press Enter
- [ ] Verify search results

### Logout & Re-login
- [ ] Go to Profile
- [ ] Click "Logout"
- [ ] Verify redirect to login
- [ ] Re-login with credentials
- [ ] Verify successful login
- [ ] Verify data persists (orders, profile, addresses)

## 📱 Responsive Testing

### Mobile View (< 430px)
- [ ] Resize browser to mobile width
- [ ] Verify layout adjusts:
  - [ ] Bottom navigation visible
  - [ ] Single column layout
  - [ ] Status bar visible (iOS style)
  - [ ] Service cards stack vertically
- [ ] Test all pages in mobile view

### Tablet View (430-1024px)
- [ ] Resize browser to tablet width
- [ ] Verify medium layout
- [ ] Check spacing adjustments

### Desktop View (> 1024px)
- [ ] Resize to desktop width
- [ ] Verify:
  - [ ] Wide layout (max-w-7xl)
  - [ ] 4-column service grid
  - [ ] No bottom navigation
  - [ ] Expanded spacing

## 🎨 Visual Testing

- [ ] Check all images load
- [ ] Verify Material Icons display
- [ ] Test hover effects on buttons
- [ ] Test active states
- [ ] Verify flash messages appear and disappear
- [ ] Check form validation (required fields)
- [ ] Test dark mode (if browser supports)

## 🐛 Error Handling

- [ ] Try invalid login
- [ ] Verify error message
- [ ] Try registering with existing email
- [ ] Verify error message
- [ ] Try booking without selecting date
- [ ] Verify validation

## ✅ Final Verification

- [ ] All pages accessible
- [ ] All features working
- [ ] No console errors
- [ ] No broken images
- [ ] Smooth navigation
- [ ] Data persists after page reload
- [ ] Session management works

## 📝 Post-Setup Tasks

- [ ] Read README.md for detailed documentation
- [ ] Review PROJECT_SUMMARY.md for features overview
- [ ] Plan customizations (if any)
- [ ] Consider deployment options
- [ ] Set up version control (Git)
  ```bash
  git init
  git add .
  git commit -m "Initial commit - FixMate platform"
  ```

## 🎉 Completion

If all checkboxes are ticked, congratulations! Your FixMate platform is fully operational!

### What's Next?

1. **Customize**: Update colors, add your services, upload images
2. **Extend**: Add new features from the suggestions in PROJECT_SUMMARY.md
3. **Deploy**: Consider deploying to Heroku, Railway, or Vercel
4. **Share**: Show your work to friends or potential clients!

---

## 🆘 Need Help?

If you encounter issues:
1. Check QUICKSTART.md for troubleshooting
2. Verify .env file configuration
3. Check Supabase dashboard for data
4. Review Flask terminal logs for errors
5. Ensure all dependencies are installed

**Happy Building! 🚀**
