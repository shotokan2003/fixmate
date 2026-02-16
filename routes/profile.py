from flask import Blueprint, render_template, request, session, redirect, url_for, flash
from models.database import UserModel, AddressModel, BookingModel
from routes.auth import login_required

bp = Blueprint('profile', __name__, url_prefix='/profile')


@bp.route('/')
@login_required
def profile():
    """User profile page"""
    user = UserModel.get_by_id(session['user_id'])
    addresses = AddressModel.get_user_addresses(session['user_id'])
    
    return render_template('profile.html', user=user, addresses=addresses)


@bp.route('/update', methods=['POST'])
@login_required
def update_profile():
    """Update user profile"""
    full_name = request.form.get('full_name')
    phone = request.form.get('phone')
    profile_image_url = request.form.get('profile_image_url')
    
    update_data = {}
    if full_name:
        update_data['full_name'] = full_name
        session['user_name'] = full_name
    if phone:
        update_data['phone'] = phone
    if profile_image_url:
        update_data['profile_image_url'] = profile_image_url
    
    if update_data:
        updated = UserModel.update_user(session['user_id'], **update_data)
        if updated:
            flash('Profile updated successfully!', 'success')
        else:
            flash('Failed to update profile.', 'error')
    
    return redirect(url_for('profile.profile'))


@bp.route('/orders')
@login_required
def orders():
    """User orders/bookings page"""
    status_filter = request.args.get('status')
    
    if status_filter:
        bookings = BookingModel.get_user_bookings(session['user_id'], status=status_filter)
    else:
        bookings = BookingModel.get_user_bookings(session['user_id'])
    
    return render_template('orders.html', bookings=bookings, current_status=status_filter)


@bp.route('/addresses/add', methods=['POST'])
@login_required
def add_address():
    """Add a new address"""
    label = request.form.get('label')
    address_line = request.form.get('address_line')
    city = request.form.get('city')
    state = request.form.get('state')
    zip_code = request.form.get('zip_code')
    is_default = request.form.get('is_default') == 'on'
    
    if not label or not address_line:
        flash('Please provide address label and address line.', 'error')
        return redirect(url_for('profile.profile'))
    
    address = AddressModel.create_address(
        user_id=session['user_id'],
        label=label,
        address_line=address_line,
        city=city,
        state=state,
        zip_code=zip_code,
        is_default=is_default
    )
    
    if address:
        flash('Address added successfully!', 'success')
    else:
        flash('Failed to add address.', 'error')
    
    return redirect(url_for('profile.profile'))


@bp.route('/addresses/<address_id>/delete', methods=['POST'])
@login_required
def delete_address(address_id):
    """Delete an address"""
    try:
        from models.database import supabase
        
        # Verify address belongs to user
        response = supabase.table('addresses').select('user_id').eq('id', address_id).execute()
        
        if response.data and response.data[0]['user_id'] == session['user_id']:
            supabase.table('addresses').delete().eq('id', address_id).execute()
            flash('Address deleted successfully!', 'success')
        else:
            flash('Address not found or you do not have permission.', 'error')
    except Exception as e:
        print(f"Error deleting address: {e}")
        flash('Failed to delete address.', 'error')
    
    return redirect(url_for('profile.profile'))
