"""
Seed data script for FixMate platform
Run this script to populate your Supabase database with sample data
"""

from models.database import supabase
import sys

def seed_service_categories():
    """Insert sample service categories"""
    print("Seeding service categories...")
    
    categories = [
        {'name': 'Cleaning', 'icon': 'cleaning_services'},
        {'name': 'Plumbing', 'icon': 'plumbing'},
        {'name': 'Electrician', 'icon': 'bolt'},
        {'name': 'AC Repair', 'icon': 'ac_unit'},
        {'name': 'Painting', 'icon': 'format_paint'},
        {'name': 'Pest Control', 'icon': 'bug_report'},
        {'name': 'Carpentry', 'icon': 'carpenter'},
        {'name': 'Appliance Repair', 'icon': 'build'},
    ]
    
    try:
        response = supabase.table('service_categories').insert(categories).execute()
        print(f"✓ Inserted {len(categories)} service categories")
        return response.data
    except Exception as e:
        print(f"✗ Error seeding categories: {e}")
        return []


def seed_services(categories):
    """Insert sample services"""
    print("Seeding services...")
    
    # Map category names to IDs
    category_map = {cat['name']: cat['id'] for cat in categories}
    
    services = [
        # Cleaning Services
        {
            'category_id': category_map.get('Cleaning'),
            'name': 'Bathroom Deep Cleaning',
            'description': 'Professional deep cleaning service for bathrooms. Includes scrubbing, sanitizing, and polishing all surfaces.',
            'price': 49.00,
            'image_url': 'https://images.unsplash.com/photo-1585421514738-01798e348b17?w=400',
            'rating': 4.8,
            'review_count': 1200,
            'is_trending': True
        },
        {
            'category_id': category_map.get('Cleaning'),
            'name': 'Full Home Cleaning',
            'description': 'Complete home cleaning service covering all rooms, dusting, mopping, and vacuuming.',
            'price': 120.00,
            'image_url': 'https://images.unsplash.com/photo-1581578731548-c64695cc6952?w=400',
            'rating': 4.9,
            'review_count': 2100,
            'is_trending': True
        },
        
        # Plumbing Services
        {
            'category_id': category_map.get('Plumbing'),
            'name': 'Pipe Leak Repair',
            'description': 'Expert plumbing service to fix leaking pipes and prevent water damage.',
            'price': 75.00,
            'image_url': 'https://images.unsplash.com/photo-1607472586893-edb57bdc0e39?w=400',
            'rating': 4.7,
            'review_count': 850,
            'is_trending': False
        },
        {
            'category_id': category_map.get('Plumbing'),
            'name': 'Toilet Installation',
            'description': 'Professional toilet installation and replacement service.',
            'price': 95.00,
            'image_url': 'https://images.unsplash.com/photo-1620626011761-996317b8d101?w=400',
            'rating': 4.6,
            'review_count': 620,
            'is_trending': False
        },
        
        # Electrician Services
        {
            'category_id': category_map.get('Electrician'),
            'name': 'Fan Repair',
            'description': 'Ceiling fan and exhaust fan repair and maintenance service.',
            'price': 15.00,
            'image_url': 'https://images.unsplash.com/photo-1621905252507-b35492cc74b4?w=400',
            'rating': 4.9,
            'review_count': 800,
            'is_trending': True
        },
        {
            'category_id': category_map.get('Electrician'),
            'name': 'Light Fixture Installation',
            'description': 'Installation of light fixtures, chandeliers, and LED lighting.',
            'price': 45.00,
            'image_url': 'https://images.unsplash.com/photo-1513506003901-1e6a229e2d15?w=400',
            'rating': 4.7,
            'review_count': 540,
            'is_trending': False
        },
        
        # AC Repair Services
        {
            'category_id': category_map.get('AC Repair'),
            'name': 'AC Checkup',
            'description': 'Complete air conditioner maintenance and checkup service.',
            'price': 65.00,
            'image_url': 'https://images.unsplash.com/photo-1631545806609-4b79b50be20c?w=400',
            'rating': 4.7,
            'review_count': 2100,
            'is_trending': True
        },
        {
            'category_id': category_map.get('AC Repair'),
            'name': 'AC Gas Refill',
            'description': 'AC refrigerant gas refill and leak detection service.',
            'price': 80.00,
            'image_url': 'https://images.unsplash.com/photo-1632249184072-691fcc22c33b?w=400',
            'rating': 4.8,
            'review_count': 1350,
            'is_trending': False
        },
        
        # Painting Services
        {
            'category_id': category_map.get('Painting'),
            'name': 'Room Painting',
            'description': 'Professional interior room painting service with quality paint.',
            'price': 150.00,
            'image_url': 'https://images.unsplash.com/photo-1589939705384-5185137a7f0f?w=400',
            'rating': 4.8,
            'review_count': 950,
            'is_trending': False
        },
        {
            'category_id': category_map.get('Painting'),
            'name': 'Exterior Wall Painting',
            'description': 'Exterior wall painting and weatherproofing service.',
            'price': 300.00,
            'image_url': 'https://images.unsplash.com/photo-1562259949-e8e7689d7828?w=400',
            'rating': 4.6,
            'review_count': 420,
            'is_trending': False
        },
        
        # Pest Control Services
        {
            'category_id': category_map.get('Pest Control'),
            'name': 'General Pest Control',
            'description': 'Comprehensive pest control treatment for cockroaches, ants, and other pests.',
            'price': 55.00,
            'image_url': 'https://images.unsplash.com/photo-1626274843817-39faf1a073bf?w=400',
            'rating': 4.7,
            'review_count': 780,
            'is_trending': False
        },
        {
            'category_id': category_map.get('Pest Control'),
            'name': 'Termite Treatment',
            'description': 'Professional termite inspection and treatment service.',
            'price': 120.00,
            'image_url': 'https://images.unsplash.com/photo-1618839965990-9d0c8f9c3a9c?w=400',
            'rating': 4.9,
            'review_count': 630,
            'is_trending': False
        },
    ]
    
    try:
        response = supabase.table('services').insert(services).execute()
        print(f"✓ Inserted {len(services)} services")
        return response.data
    except Exception as e:
        print(f"✗ Error seeding services: {e}")
        return []


def seed_promos():
    """Insert sample promotional offers"""
    print("Seeding promotional offers...")
    
    promos = [
        {
            'title': 'First time home cleaning',
            'description': 'Get 20% off on your first home cleaning service',
            'discount_percentage': 20,
            'image_url': 'https://images.unsplash.com/photo-1581578731548-c64695cc6952?w=800',
            'is_active': True,
            'valid_until': '2026-12-31T23:59:59'
        },
        {
            'title': 'AC Summer Special',
            'description': 'Special discount on AC maintenance during summer',
            'discount_percentage': 15,
            'image_url': 'https://images.unsplash.com/photo-1631545806609-4b79b50be20c?w=800',
            'is_active': True,
            'valid_until': '2026-08-31T23:59:59'
        },
    ]
    
    try:
        response = supabase.table('promos').insert(promos).execute()
        print(f"✓ Inserted {len(promos)} promotional offers")
        return response.data
    except Exception as e:
        print(f"✗ Error seeding promos: {e}")
        return []


def main():
    """Main function to run all seed operations"""
    print("\n" + "="*50)
    print("FixMate Database Seeding Script")
    print("="*50 + "\n")
    
    print("WARNING: This will insert sample data into your Supabase database.")
    print("Make sure you have configured your .env file with correct Supabase credentials.\n")
    
    confirm = input("Do you want to continue? (yes/no): ")
    if confirm.lower() != 'yes':
        print("Seeding cancelled.")
        sys.exit(0)
    
    print("\nStarting database seeding...\n")
    
    # Seed in order (categories first, then services that depend on them)
    categories = seed_service_categories()
    
    if categories:
        services = seed_services(categories)
    
    promos = seed_promos()
    
    print("\n" + "="*50)
    print("Database seeding completed!")
    print("="*50 + "\n")
    print("You can now run the Flask application with: python app.py")
    print("Don't forget to create your .env file based on .env.example")


if __name__ == '__main__':
    main()
