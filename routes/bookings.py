from flask import Blueprint, render_template, request, session, redirect, url_for, flash
from models.database import BookingModel, ServiceModel, AddressModel, ReviewModel
from routes.auth import login_required

bp = Blueprint('bookings', __name__, url_prefix='/bookings')


@bp.route('/create/<service_id>', methods=['GET', 'POST'])
@login_required
def create_booking(service_id):
    """Create a new booking"""
    service = ServiceModel.get_by_id(service_id)
    
    if not service:
        flash('Service not found.', 'error')
        return redirect(url_for('home'))
    
    if request.method == 'POST':
        address_id = request.form.get('address_id')
        booking_date = request.form.get('booking_date')
        booking_time = request.form.get('booking_time')
        notes = request.form.get('notes')
        
        # Validation
        if not all([address_id, booking_date, booking_time]):
            flash('Please fill in all required fields.', 'error')
            addresses = AddressModel.get_user_addresses(session['user_id'])
            return render_template('booking.html', service=service, addresses=addresses)
        
        # Create booking
        booking = BookingModel.create_booking(
            user_id=session['user_id'],
            service_id=service_id,
            address_id=address_id,
            booking_date=booking_date,
            booking_time=booking_time,
            total_price=service['price'],
            notes=notes
        )
        
        if booking:
            flash('Booking created successfully!', 'success')
            return redirect(url_for('profile.orders'))
        else:
            flash('Failed to create booking. Please try again.', 'error')
    
    # Get user addresses for the form
    addresses = AddressModel.get_user_addresses(session['user_id'])
    
    return render_template('booking.html', service=service, addresses=addresses)


@bp.route('/<booking_id>')
@login_required
def booking_detail(booking_id):
    """View booking details"""
    booking = BookingModel.get_by_id(booking_id)
    
    if not booking:
        flash('Booking not found.', 'error')
        return redirect(url_for('profile.orders'))
    
    # Check if booking belongs to current user
    if booking['user_id'] != session['user_id']:
        flash('You do not have permission to view this booking.', 'error')
        return redirect(url_for('profile.orders'))
    
    return render_template('booking_detail.html', booking=booking)


@bp.route('/<booking_id>/cancel', methods=['POST'])
@login_required
def cancel_booking(booking_id):
    """Cancel a booking"""
    booking = BookingModel.get_by_id(booking_id)
    
    if not booking:
        flash('Booking not found.', 'error')
        return redirect(url_for('profile.orders'))
    
    # Check if booking belongs to current user
    if booking['user_id'] != session['user_id']:
        flash('You do not have permission to cancel this booking.', 'error')
        return redirect(url_for('profile.orders'))
    
    # Check if booking can be cancelled
    if booking['status'] in ['completed', 'cancelled']:
        flash('This booking cannot be cancelled.', 'error')
        return redirect(url_for('profile.orders'))
    
    # Update booking status
    updated = BookingModel.update_status(booking_id, 'cancelled')
    
    if updated:
        flash('Booking cancelled successfully.', 'success')
    else:
        flash('Failed to cancel booking.', 'error')
    
    return redirect(url_for('profile.orders'))


@bp.route('/<booking_id>/review', methods=['GET', 'POST'])
@login_required
def add_review(booking_id):
    """Add a review for a completed booking"""
    booking = BookingModel.get_by_id(booking_id)
    
    if not booking:
        flash('Booking not found.', 'error')
        return redirect(url_for('profile.orders'))
    
    # Check if booking belongs to current user
    if booking['user_id'] != session['user_id']:
        flash('You do not have permission to review this booking.', 'error')
        return redirect(url_for('profile.orders'))
    
    # Check if booking is completed
    if booking['status'] != 'completed':
        flash('You can only review completed bookings.', 'error')
        return redirect(url_for('profile.orders'))
    
    if request.method == 'POST':
        rating = request.form.get('rating')
        comment = request.form.get('comment')
        
        if not rating:
            flash('Please provide a rating.', 'error')
            return render_template('add_review.html', booking=booking)
        
        # Create review
        review = ReviewModel.create_review(
            booking_id=booking_id,
            user_id=session['user_id'],
            service_id=booking['service_id'],
            rating=int(rating),
            comment=comment
        )
        
        if review:
            flash('Review submitted successfully!', 'success')
            return redirect(url_for('profile.orders'))
        else:
            flash('Failed to submit review.', 'error')
    
    return render_template('add_review.html', booking=booking)
