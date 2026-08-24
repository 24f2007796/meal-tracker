from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime, timedelta
from models import db, Food, DiaryEntry, Profile
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)
CORS(app)
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(BASE_DIR, 'calorie_tracker.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)


def compute_nutrition(food, total_grams, component_grams=None):
    """Compute calories/macros for a logged serving.
    If the food has a component (e.g. chicken inside chicken curry),
    split the total serving between the component and the base/gravy.
    """
    if food.has_component and component_grams is not None:
        component_grams = max(0, min(component_grams, total_grams))
        gravy_grams = max(0, total_grams - component_grams)
        cal = (component_grams / 100.0) * food.component_cal_per_100g + (gravy_grams / 100.0) * food.base_cal_per_100g
        protein = (component_grams / 100.0) * food.component_protein_per_100g + (gravy_grams / 100.0) * food.base_protein_per_100g
        carbs = (component_grams / 100.0) * food.component_carbs_per_100g + (gravy_grams / 100.0) * food.base_carbs_per_100g
        fat = (component_grams / 100.0) * food.component_fat_per_100g + (gravy_grams / 100.0) * food.base_fat_per_100g
        fiber = (gravy_grams / 100.0) * (food.fiber_per_100g or 0)
    else:
        cal = (total_grams / 100.0) * food.cal_per_100g
        protein = (total_grams / 100.0) * food.protein_per_100g
        carbs = (total_grams / 100.0) * food.carbs_per_100g
        fat = (total_grams / 100.0) * food.fat_per_100g
        fiber = (total_grams / 100.0) * (food.fiber_per_100g or 0)
    return {
        'calories': round(cal, 1),
        'protein': round(protein, 1),
        'carbs': round(carbs, 1),
        'fat': round(fat, 1),
        'fiber': round(fiber, 1),
    }


# ---------- FOODS ----------

@app.route('/api/foods', methods=['GET'])
def get_foods():
    search = request.args.get('search', '').strip().lower()
    diet = request.args.get('diet', '').strip().lower()  # veg / nonveg / egg
    category = request.args.get('category', '').strip()

    query = Food.query
    if search:
        query = query.filter(Food.name.ilike(f'%{search}%'))
    if diet and diet != 'all':
        query = query.filter(Food.diet_type == diet)
    if category:
        query = query.filter(Food.category == category)

    foods = query.order_by(Food.name.asc()).all()
    return jsonify([f.to_dict() for f in foods])


@app.route('/api/foods/<int:food_id>', methods=['GET'])
def get_food(food_id):
    food = Food.query.get_or_404(food_id)
    return jsonify(food.to_dict())


@app.route('/api/foods', methods=['POST'])
def create_food():
    data = request.get_json()
    food = Food(
        name=data['name'],
        category=data.get('category', 'Custom'),
        diet_type=data.get('diet_type', 'veg'),
        cal_per_100g=data.get('cal_per_100g', 0),
        protein_per_100g=data.get('protein_per_100g', 0),
        carbs_per_100g=data.get('carbs_per_100g', 0),
        fat_per_100g=data.get('fat_per_100g', 0),
        fiber_per_100g=data.get('fiber_per_100g', 0),
        units=data.get('units', [{'label': 'grams', 'grams': 1}]),
        has_component=False,
        is_custom=True,
    )
    db.session.add(food)
    db.session.commit()
    return jsonify(food.to_dict()), 201


@app.route('/api/categories', methods=['GET'])
def get_categories():
    cats = db.session.query(Food.category).distinct().order_by(Food.category.asc()).all()
    return jsonify([c[0] for c in cats])


# ---------- DIARY ----------

@app.route('/api/diary', methods=['GET'])
def get_diary():
    date = request.args.get('date')
    if not date:
        date = datetime.now().strftime('%Y-%m-%d')
    entries = DiaryEntry.query.filter_by(date=date).order_by(DiaryEntry.id.asc()).all()
    return jsonify([e.to_dict() for e in entries])


@app.route('/api/diary', methods=['POST'])
def add_diary_entry():
    data = request.get_json()
    date = data.get('date') or datetime.now().strftime('%Y-%m-%d')
    meal_type = data['meal_type']
    food_id = data.get('food_id')
    unit_label = data.get('unit_label', 'grams')
    total_grams = float(data['total_grams'])
    component_grams = data.get('component_grams')
    component_grams = float(component_grams) if component_grams not in (None, '') else None

    food = Food.query.get_or_404(food_id)
    nutrition = compute_nutrition(food, total_grams, component_grams)

    entry = DiaryEntry(
        date=date,
        meal_type=meal_type,
        food_id=food.id,
        food_name=food.name,
        unit_label=unit_label,
        total_grams=total_grams,
        component_grams=component_grams,
        component_name=food.component_name if food.has_component else None,
        calories=nutrition['calories'],
        protein=nutrition['protein'],
        carbs=nutrition['carbs'],
        fat=nutrition['fat'],
        fiber=nutrition['fiber'],
    )
    db.session.add(entry)
    db.session.commit()
    return jsonify(entry.to_dict()), 201


@app.route('/api/diary/<int:entry_id>', methods=['PUT'])
def update_diary_entry(entry_id):
    entry = DiaryEntry.query.get_or_404(entry_id)
    data = request.get_json()
    food = Food.query.get_or_404(entry.food_id)

    total_grams = float(data.get('total_grams', entry.total_grams))
    component_grams = data.get('component_grams', entry.component_grams)
    component_grams = float(component_grams) if component_grams not in (None, '') else None
    meal_type = data.get('meal_type', entry.meal_type)

    nutrition = compute_nutrition(food, total_grams, component_grams)

    entry.total_grams = total_grams
    entry.component_grams = component_grams
    entry.meal_type = meal_type
    entry.calories = nutrition['calories']
    entry.protein = nutrition['protein']
    entry.carbs = nutrition['carbs']
    entry.fat = nutrition['fat']
    entry.fiber = nutrition['fiber']
    db.session.commit()
    return jsonify(entry.to_dict())


@app.route('/api/diary/<int:entry_id>', methods=['DELETE'])
def delete_diary_entry(entry_id):
    entry = DiaryEntry.query.get_or_404(entry_id)
    db.session.delete(entry)
    db.session.commit()
    return '', 204


@app.route('/api/diary/trends', methods=['GET'])
def get_trends():
    days = int(request.args.get('days', 7))
    end = datetime.now().date()
    start = end - timedelta(days=days - 1)

    results = []
    d = start
    while d <= end:
        date_str = d.strftime('%Y-%m-%d')
        entries = DiaryEntry.query.filter_by(date=date_str).all()
        totals = {
            'date': date_str,
            'calories': round(sum(e.calories for e in entries), 1),
            'protein': round(sum(e.protein for e in entries), 1),
            'carbs': round(sum(e.carbs for e in entries), 1),
            'fat': round(sum(e.fat for e in entries), 1),
        }
        results.append(totals)
        d += timedelta(days=1)

    return jsonify(results)


@app.route('/api/diary/most-logged', methods=['GET'])
def most_logged():
    days = int(request.args.get('days', 30))
    end = datetime.now().date()
    start = end - timedelta(days=days - 1)
    entries = DiaryEntry.query.filter(DiaryEntry.date >= start.strftime('%Y-%m-%d')).all()
    counts = {}
    for e in entries:
        counts[e.food_name] = counts.get(e.food_name, 0) + 1
    sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:8]
    return jsonify([{'name': n, 'count': c} for n, c in sorted_counts])


# ---------- PROFILE ----------

@app.route('/api/profile', methods=['GET'])
def get_profile():
    profile = Profile.query.first()
    if not profile:
        profile = Profile()
        db.session.add(profile)
        db.session.commit()
    return jsonify(profile.to_dict())


@app.route('/api/profile', methods=['POST'])
def update_profile():
    data = request.get_json()
    profile = Profile.query.first()
    if not profile:
        profile = Profile()
        db.session.add(profile)

    for field in ['age', 'weight_kg', 'height_cm', 'gender', 'activity_level',
                  'goal_calories', 'goal_protein', 'goal_carbs', 'goal_fat',
                  'diet_preference', 'auto_calculate']:
        if field in data:
            setattr(profile, field, data[field])

    db.session.commit()
    return jsonify(profile.to_dict())


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        if Food.query.count() == 0:
            from seed_data import seed
            seed(db)
    app.run(debug=True, port=5000)
