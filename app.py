from flask import Flask, render_template, session
from flask_session import Session
from config import SECRET_KEY
from routes import auth, services, bookings, profile
from models.database import ServiceModel, CategoryModel, PromoModel

app = Flask(__name__)
app.config['SECRET_KEY'] = SECRET_KEY
app.config['SESSION_TYPE'] = 'filesystem'
app.config['SESSION_PERMANENT'] = False

# Initialize Flask-Session
Session(app)

# Register blueprints
app.register_blueprint(auth.bp)
app.register_blueprint(services.bp)
app.register_blueprint(bookings.bp)
app.register_blueprint(profile.bp)


@app.route('/')
def home():
    """Home page"""
    # Get trending services
    trending_services = ServiceModel.get_trending_services()
    
    # Get service categories
    categories = CategoryModel.get_all_categories()
    
    # Get active promos
    promos = PromoModel.get_active_promos()
    
    # Get default address if user is logged in
    default_address = None
    if 'user_id' in session:
        from models.database import AddressModel
        default_address = AddressModel.get_default_address(session['user_id'])
    
    return render_template('home.html', 
                         trending_services=trending_services,
                         categories=categories,
                         promos=promos,
                         default_address=default_address)


@app.errorhandler(404)
def not_found(error):
    """404 error handler"""
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_error(error):
    """500 error handler"""
    return render_template('500.html'), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
