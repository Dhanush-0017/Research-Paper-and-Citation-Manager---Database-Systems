"""CRUD routes for Venue entity."""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, Venue

venues_bp = Blueprint('venues', __name__, url_prefix='/venues')


@venues_bp.route('/')
def list_venues():
    venues = Venue.query.order_by(Venue.name).all()
    return render_template('venues/list.html', venues=venues)


@venues_bp.route('/create', methods=['GET', 'POST'])
def create_venue():
    if request.method == 'POST':
        venue = Venue(
            name=request.form['name'],
            type=request.form['type'],
            publisher=request.form.get('publisher', ''),
            country=request.form.get('country', '')
        )
        db.session.add(venue)
        db.session.commit()
        flash('Venue created successfully!', 'success')
        return redirect(url_for('venues.list_venues'))
    return render_template('venues/create.html')


@venues_bp.route('/<int:venue_id>')
def view_venue(venue_id):
    venue = Venue.query.get_or_404(venue_id)
    return render_template('venues/view.html', venue=venue)


@venues_bp.route('/<int:venue_id>/edit', methods=['GET', 'POST'])
def edit_venue(venue_id):
    venue = Venue.query.get_or_404(venue_id)
    if request.method == 'POST':
        venue.name = request.form['name']
        venue.type = request.form['type']
        venue.publisher = request.form.get('publisher', '')
        venue.country = request.form.get('country', '')
        db.session.commit()
        flash('Venue updated successfully!', 'success')
        return redirect(url_for('venues.view_venue', venue_id=venue.venue_id))
    return render_template('venues/edit.html', venue=venue)


@venues_bp.route('/<int:venue_id>/delete', methods=['POST'])
def delete_venue(venue_id):
    venue = Venue.query.get_or_404(venue_id)
    db.session.delete(venue)
    db.session.commit()
    flash('Venue deleted successfully!', 'success')
    return redirect(url_for('venues.list_venues'))
