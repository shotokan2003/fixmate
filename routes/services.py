from flask import Blueprint, render_template, request
from models.database import ServiceModel, CategoryModel, ReviewModel

bp = Blueprint('services', __name__, url_prefix='/services')


@bp.route('/')
def service_list():
    """Display all services"""
    services = ServiceModel.get_all_services()
    categories = CategoryModel.get_all_categories()
    return render_template('service_list.html', services=services, categories=categories)


@bp.route('/<service_id>')
def service_detail(service_id):
    """Display service details"""
    service = ServiceModel.get_by_id(service_id)
    
    if not service:
        return render_template('404.html'), 404
    
    # Get reviews for this service
    reviews = ReviewModel.get_service_reviews(service_id)
    
    # Get similar services from the same category
    similar_services = []
    if service.get('category_id'):
        all_category_services = ServiceModel.get_by_category(service['category_id'])
        similar_services = [s for s in all_category_services if s['id'] != service_id][:3]
    
    return render_template('service_detail.html', 
                         service=service, 
                         reviews=reviews,
                         similar_services=similar_services)


@bp.route('/category/<category_id>')
def services_by_category(category_id):
    """Display services by category"""
    services = ServiceModel.get_by_category(category_id)
    categories = CategoryModel.get_all_categories()
    
    # Find the current category name
    current_category = None
    for cat in categories:
        if cat['id'] == category_id:
            current_category = cat
            break
    
    return render_template('service_list.html', 
                         services=services, 
                         categories=categories,
                         current_category=current_category)


@bp.route('/search')
def search_services():
    """Search for services"""
    query = request.args.get('q', '').lower()
    
    if not query:
        return render_template('service_list.html', services=[], categories=[])
    
    # Get all services and filter by name or description
    all_services = ServiceModel.get_all_services()
    filtered_services = [
        s for s in all_services 
        if query in s['name'].lower() or (s.get('description') and query in s['description'].lower())
    ]
    
    categories = CategoryModel.get_all_categories()
    
    return render_template('service_list.html', 
                         services=filtered_services, 
                         categories=categories,
                         search_query=query)
