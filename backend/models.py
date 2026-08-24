from flask_sqlalchemy import SQLAlchemy
import json

db = SQLAlchemy()


class Food(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    category = db.Column(db.String(80), nullable=False)
    diet_type = db.Column(db.String(20), nullable=False, default='veg')  # veg / nonveg / egg
    is_custom = db.Column(db.Boolean, default=False)

    # per-100g base nutrition (used directly for simple foods,
    # or as the "gravy/base" values when has_component is True)
    cal_per_100g = db.Column(db.Float, default=0)
    protein_per_100g = db.Column(db.Float, default=0)
    carbs_per_100g = db.Column(db.Float, default=0)
    fat_per_100g = db.Column(db.Float, default=0)
    fiber_per_100g = db.Column(db.Float, default=0)

    # household units, stored as JSON: [{"label": "1 katori", "grams": 150}, ...]
    units_json = db.Column(db.Text, default='[]')

    # composite dish support (e.g. chicken curry -> component = chicken)
    has_component = db.Column(db.Boolean, default=False)
    component_name = db.Column(db.String(80), nullable=True)
    component_cal_per_100g = db.Column(db.Float, default=0)
    component_protein_per_100g = db.Column(db.Float, default=0)
    component_carbs_per_100g = db.Column(db.Float, default=0)
    component_fat_per_100g = db.Column(db.Float, default=0)
    base_cal_per_100g = db.Column(db.Float, default=0)
    base_protein_per_100g = db.Column(db.Float, default=0)
    base_carbs_per_100g = db.Column(db.Float, default=0)
    base_fat_per_100g = db.Column(db.Float, default=0)
    default_component_grams = db.Column(db.Float, default=0)
    default_total_grams = db.Column(db.Float, default=0)

    @property
    def units(self):
        return json.loads(self.units_json or '[]')

    @units.setter
    def units(self, value):
        self.units_json = json.dumps(value)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'category': self.category,
            'diet_type': self.diet_type,
            'is_custom': self.is_custom,
            'cal_per_100g': self.cal_per_100g,
            'protein_per_100g': self.protein_per_100g,
            'carbs_per_100g': self.carbs_per_100g,
            'fat_per_100g': self.fat_per_100g,
            'fiber_per_100g': self.fiber_per_100g,
            'units': self.units,
            'has_component': self.has_component,
            'component_name': self.component_name,
            'component_cal_per_100g': self.component_cal_per_100g,
            'component_protein_per_100g': self.component_protein_per_100g,
            'component_carbs_per_100g': self.component_carbs_per_100g,
            'component_fat_per_100g': self.component_fat_per_100g,
            'base_cal_per_100g': self.base_cal_per_100g,
            'base_protein_per_100g': self.base_protein_per_100g,
            'base_carbs_per_100g': self.base_carbs_per_100g,
            'base_fat_per_100g': self.base_fat_per_100g,
            'default_component_grams': self.default_component_grams,
            'default_total_grams': self.default_total_grams,
        }


class DiaryEntry(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.String(10), nullable=False, index=True)  # YYYY-MM-DD
    meal_type = db.Column(db.String(20), nullable=False)  # Breakfast/Lunch/Snacks/Dinner
    food_id = db.Column(db.Integer, db.ForeignKey('food.id'), nullable=False)
    food_name = db.Column(db.String(120), nullable=False)  # snapshot
    unit_label = db.Column(db.String(40), default='grams')
    total_grams = db.Column(db.Float, nullable=False)
    component_grams = db.Column(db.Float, nullable=True)
    component_name = db.Column(db.String(80), nullable=True)

    calories = db.Column(db.Float, default=0)
    protein = db.Column(db.Float, default=0)
    carbs = db.Column(db.Float, default=0)
    fat = db.Column(db.Float, default=0)
    fiber = db.Column(db.Float, default=0)

    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def to_dict(self):
        return {
            'id': self.id,
            'date': self.date,
            'meal_type': self.meal_type,
            'food_id': self.food_id,
            'food_name': self.food_name,
            'unit_label': self.unit_label,
            'total_grams': self.total_grams,
            'component_grams': self.component_grams,
            'component_name': self.component_name,
            'calories': self.calories,
            'protein': self.protein,
            'carbs': self.carbs,
            'fat': self.fat,
            'fiber': self.fiber,
        }


class Profile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    age = db.Column(db.Integer, default=25)
    weight_kg = db.Column(db.Float, default=65)
    height_cm = db.Column(db.Float, default=170)
    gender = db.Column(db.String(10), default='male')
    activity_level = db.Column(db.String(20), default='moderate')
    diet_preference = db.Column(db.String(20), default='all')  # veg / nonveg / egg / all
    auto_calculate = db.Column(db.Boolean, default=True)

    goal_calories = db.Column(db.Float, default=2000)
    goal_protein = db.Column(db.Float, default=100)
    goal_carbs = db.Column(db.Float, default=250)
    goal_fat = db.Column(db.Float, default=65)

    def to_dict(self):
        return {
            'age': self.age,
            'weight_kg': self.weight_kg,
            'height_cm': self.height_cm,
            'gender': self.gender,
            'activity_level': self.activity_level,
            'diet_preference': self.diet_preference,
            'auto_calculate': self.auto_calculate,
            'goal_calories': self.goal_calories,
            'goal_protein': self.goal_protein,
            'goal_carbs': self.goal_carbs,
            'goal_fat': self.goal_fat,
        }
