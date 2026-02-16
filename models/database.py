from supabase import create_client, Client
from config import SUPABASE_URL, SUPABASE_KEY
import bcrypt
from datetime import datetime

# Initialize Supabase client
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)


class UserModel:
    @staticmethod
    def create_user(email, password, full_name, phone=None):
        """Create a new user"""
        try:
            password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
            
            data = {
                'email': email,
                'password_hash': password_hash,
                'full_name': full_name,
                'phone': phone
            }
            
            response = supabase.table('users').insert(data).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            print(f"Error creating user: {e}")
            return None
    
    @staticmethod
    def authenticate(email, password):
        """Authenticate user with email and password"""
        try:
            response = supabase.table('users').select('*').eq('email', email).execute()
            
            if response.data and len(response.data) > 0:
                user = response.data[0]
                if bcrypt.checkpw(password.encode('utf-8'), user['password_hash'].encode('utf-8')):
                    return user
            return None
        except Exception as e:
            print(f"Error authenticating user: {e}")
            return None
    
    @staticmethod
    def get_by_id(user_id):
        """Get user by ID"""
        try:
            response = supabase.table('users').select('*').eq('id', user_id).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            print(f"Error getting user: {e}")
            return None
    
    @staticmethod
    def update_user(user_id, **kwargs):
        """Update user information"""
        try:
            kwargs['updated_at'] = datetime.now().isoformat()
            response = supabase.table('users').update(kwargs).eq('id', user_id).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            print(f"Error updating user: {e}")
            return None


class AddressModel:
    @staticmethod
    def create_address(user_id, label, address_line, city=None, state=None, zip_code=None, is_default=False):
        """Create a new address for user"""
        try:
            data = {
                'user_id': user_id,
                'label': label,
                'address_line': address_line,
                'city': city,
                'state': state,
                'zip_code': zip_code,
                'is_default': is_default
            }
            
            response = supabase.table('addresses').insert(data).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            print(f"Error creating address: {e}")
            return None
    
    @staticmethod
    def get_user_addresses(user_id):
        """Get all addresses for a user"""
        try:
            response = supabase.table('addresses').select('*').eq('user_id', user_id).execute()
            return response.data if response.data else []
        except Exception as e:
            print(f"Error getting addresses: {e}")
            return []
    
    @staticmethod
    def get_default_address(user_id):
        """Get user's default address"""
        try:
            response = supabase.table('addresses').select('*').eq('user_id', user_id).eq('is_default', True).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            print(f"Error getting default address: {e}")
            return None


class ServiceModel:
    @staticmethod
    def get_all_services():
        """Get all services"""
        try:
            response = supabase.table('services').select('*, service_categories(name, icon)').execute()
            return response.data if response.data else []
        except Exception as e:
            print(f"Error getting services: {e}")
            return []
    
    @staticmethod
    def get_trending_services():
        """Get trending services"""
        try:
            response = supabase.table('services').select('*').eq('is_trending', True).limit(10).execute()
            return response.data if response.data else []
        except Exception as e:
            print(f"Error getting trending services: {e}")
            return []
    
    @staticmethod
    def get_by_id(service_id):
        """Get service by ID"""
        try:
            response = supabase.table('services').select('*, service_categories(name, icon)').eq('id', service_id).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            print(f"Error getting service: {e}")
            return None
    
    @staticmethod
    def get_by_category(category_id):
        """Get services by category"""
        try:
            response = supabase.table('services').select('*').eq('category_id', category_id).execute()
            return response.data if response.data else []
        except Exception as e:
            print(f"Error getting services by category: {e}")
            return []


class CategoryModel:
    @staticmethod
    def get_all_categories():
        """Get all service categories"""
        try:
            response = supabase.table('service_categories').select('*').execute()
            return response.data if response.data else []
        except Exception as e:
            print(f"Error getting categories: {e}")
            return []


class BookingModel:
    @staticmethod
    def create_booking(user_id, service_id, address_id, booking_date, booking_time, total_price, notes=None):
        """Create a new booking"""
        try:
            data = {
                'user_id': user_id,
                'service_id': service_id,
                'address_id': address_id,
                'booking_date': booking_date,
                'booking_time': booking_time,
                'total_price': total_price,
                'notes': notes,
                'status': 'pending'
            }
            
            response = supabase.table('bookings').insert(data).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            print(f"Error creating booking: {e}")
            return None
    
    @staticmethod
    def get_user_bookings(user_id, status=None):
        """Get all bookings for a user"""
        try:
            query = supabase.table('bookings').select('*, services(name, image_url), addresses(address_line, city)').eq('user_id', user_id)
            
            if status:
                query = query.eq('status', status)
            
            response = query.order('created_at', desc=True).execute()
            return response.data if response.data else []
        except Exception as e:
            print(f"Error getting bookings: {e}")
            return []
    
    @staticmethod
    def update_status(booking_id, status):
        """Update booking status"""
        try:
            data = {'status': status, 'updated_at': datetime.now().isoformat()}
            response = supabase.table('bookings').update(data).eq('id', booking_id).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            print(f"Error updating booking status: {e}")
            return None
    
    @staticmethod
    def get_by_id(booking_id):
        """Get booking by ID"""
        try:
            response = supabase.table('bookings').select('*, services(name, price, image_url), addresses(*)').eq('id', booking_id).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            print(f"Error getting booking: {e}")
            return None


class PromoModel:
    @staticmethod
    def get_active_promos():
        """Get all active promos"""
        try:
            response = supabase.table('promos').select('*').eq('is_active', True).execute()
            return response.data if response.data else []
        except Exception as e:
            print(f"Error getting promos: {e}")
            return []


class ReviewModel:
    @staticmethod
    def create_review(booking_id, user_id, service_id, rating, comment=None):
        """Create a new review"""
        try:
            data = {
                'booking_id': booking_id,
                'user_id': user_id,
                'service_id': service_id,
                'rating': rating,
                'comment': comment
            }
            
            response = supabase.table('reviews').insert(data).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            print(f"Error creating review: {e}")
            return None
    
    @staticmethod
    def get_service_reviews(service_id):
        """Get all reviews for a service"""
        try:
            response = supabase.table('reviews').select('*, users(full_name, profile_image_url)').eq('service_id', service_id).order('created_at', desc=True).execute()
            return response.data if response.data else []
        except Exception as e:
            print(f"Error getting reviews: {e}")
            return []
