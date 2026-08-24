"""
Seeds the Food table with ~115 Indian + Western home-food items.
Values are typical per-100g estimates for home-cooked style preparation,
meant for everyday personal tracking (not lab-precise).
"""
from models import Food

# Simple foods: (name, category, diet_type, cal, protein, carbs, fat, fiber, units[(label,grams),...])
SIMPLE_FOODS = [
    # Indian Grains & Breads
    ("Steamed Rice", "Indian Grains & Breads", "veg", 130, 2.7, 28, 0.3, 0.4, [("1 katori (cooked)", 150), ("1 cup (cooked)", 186)]),
    ("Jeera Rice", "Indian Grains & Breads", "veg", 150, 2.9, 27, 4, 0.5, [("1 katori", 150)]),
    ("Curd Rice", "Indian Grains & Breads", "veg", 120, 3.2, 20, 3, 0.4, [("1 katori", 150)]),
    ("Veg Pulao", "Indian Grains & Breads", "veg", 160, 3.5, 26, 4.5, 1.2, [("1 katori", 180)]),
    ("Roti / Chapati", "Indian Grains & Breads", "veg", 300, 10, 55, 5, 8, [("1 roti", 40)]),
    ("Phulka (no oil)", "Indian Grains & Breads", "veg", 290, 9, 58, 2, 8, [("1 phulka", 35)]),
    ("Paratha Plain", "Indian Grains & Breads", "veg", 330, 7, 45, 13, 5, [("1 paratha", 60)]),
    ("Aloo Paratha", "Indian Grains & Breads", "veg", 260, 5, 33, 11, 3, [("1 paratha", 100)]),
    ("Gobi Paratha", "Indian Grains & Breads", "veg", 250, 6, 30, 11, 4, [("1 paratha", 90)]),
    ("Puri", "Indian Grains & Breads", "veg", 380, 6, 45, 19, 2, [("1 puri", 25)]),
    ("Naan", "Indian Grains & Breads", "veg", 310, 9, 50, 8, 2, [("1 naan", 90)]),
    ("Idli", "Indian Grains & Breads", "veg", 130, 4, 27, 0.5, 1, [("1 idli", 40)]),
    ("Dosa Plain", "Indian Grains & Breads", "veg", 168, 4, 28, 5, 1, [("1 dosa", 80)]),
    ("Masala Dosa", "Indian Grains & Breads", "veg", 190, 4, 27, 7, 1.5, [("1 dosa", 150)]),
    ("Rava Dosa", "Indian Grains & Breads", "veg", 200, 4, 25, 9, 1, [("1 dosa", 90)]),
    ("Upma", "Indian Grains & Breads", "veg", 150, 3.5, 22, 5, 2, [("1 katori", 180)]),
    ("Poha", "Indian Grains & Breads", "veg", 130, 2.5, 24, 3, 1.5, [("1 katori", 150)]),
    ("Dalia (broken wheat)", "Indian Grains & Breads", "veg", 90, 3, 18, 0.5, 3, [("1 katori", 200)]),

    # Indian Dal & Legumes
    ("Toor Dal", "Indian Dal & Legumes", "veg", 116, 7, 20, 1, 5, [("1 katori", 150)]),
    ("Moong Dal", "Indian Dal & Legumes", "veg", 105, 7, 19, 0.5, 4, [("1 katori", 150)]),
    ("Chana Dal", "Indian Dal & Legumes", "veg", 164, 8, 27, 2.6, 5, [("1 katori", 150)]),
    ("Masoor Dal", "Indian Dal & Legumes", "veg", 116, 9, 20, 0.4, 4, [("1 katori", 150)]),
    ("Rajma", "Indian Dal & Legumes", "veg", 140, 8, 20, 3, 6, [("1 katori", 150)]),
    ("Chole / Chana Masala", "Indian Dal & Legumes", "veg", 165, 8, 22, 5, 6, [("1 katori", 180)]),
    ("Sambar", "Indian Dal & Legumes", "veg", 80, 4, 12, 2, 2.5, [("1 katori", 180)]),
    ("Dal Makhani", "Indian Dal & Legumes", "veg", 190, 7, 17, 11, 4, [("1 katori", 180)]),
    ("Kadhi", "Indian Dal & Legumes", "veg", 95, 3, 9, 5, 1, [("1 katori", 180)]),

    # Indian Sabzi
    ("Aloo Gobi", "Indian Sabzi", "veg", 120, 2.5, 14, 6, 3, [("1 katori", 150)]),
    ("Bhindi Masala", "Indian Sabzi", "veg", 110, 2, 9, 7, 3.5, [("1 katori", 150)]),
    ("Baingan Bharta", "Indian Sabzi", "veg", 100, 2, 8, 7, 3, [("1 katori", 150)]),
    ("Mixed Veg Curry", "Indian Sabzi", "veg", 100, 2.5, 11, 5, 3, [("1 katori", 150)]),
    ("Mixed Sabzi (dry)", "Indian Sabzi", "veg", 130, 3, 10, 8, 3, [("1 katori", 120)]),

    # Indian Non-Veg (simple, no component split)
    ("Chicken Tikka", "Indian Non-Veg", "nonveg", 190, 27, 3, 8, 0, [("100g serving", 100), ("6 pieces", 150)]),
    ("Egg Bhurji", "Indian Non-Veg", "egg", 180, 11, 3, 14, 0.5, [("1 serving (2 eggs)", 120)]),

    # Indian Dairy & Sides
    ("Curd / Dahi (plain)", "Indian Dairy & Sides", "veg", 60, 3.5, 4.7, 3.3, 0, [("1 katori", 150), ("1 cup", 200)]),
    ("Paneer (raw)", "Indian Dairy & Sides", "veg", 265, 18, 1.2, 21, 0, [("100g", 100), ("1 cube (~20g)", 20)]),
    ("Ghee", "Indian Dairy & Sides", "veg", 900, 0, 0, 100, 0, [("1 tbsp", 13), ("1 tsp", 5)]),
    ("Butter", "Indian Dairy & Sides", "veg", 717, 0.9, 0.1, 81, 0, [("1 tbsp", 14), ("1 tsp", 5)]),
    ("Milk (whole)", "Indian Dairy & Sides", "veg", 61, 3.2, 4.8, 3.3, 0, [("1 glass", 200), ("1 cup", 240)]),
    ("Buttermilk / Chaas", "Indian Dairy & Sides", "veg", 40, 2, 4, 1.5, 0, [("1 glass", 200)]),
    ("Raita", "Indian Dairy & Sides", "veg", 70, 2.5, 6, 4, 0.5, [("1 katori", 150)]),

    # Indian Snacks
    ("Samosa", "Indian Snacks", "veg", 260, 4, 28, 15, 2, [("1 piece", 60)]),
    ("Pakora (mixed veg)", "Indian Snacks", "veg", 280, 5, 25, 18, 2.5, [("1 serving (4-5 pcs)", 80)]),
    ("Vada Pav", "Indian Snacks", "veg", 290, 6, 38, 12, 2, [("1 piece", 120)]),
    ("Dhokla", "Indian Snacks", "veg", 160, 5, 25, 4, 2, [("4 pieces", 100)]),
    ("Bhel Puri", "Indian Snacks", "veg", 190, 4, 30, 6, 3, [("1 plate", 150)]),
    ("Sev Puri", "Indian Snacks", "veg", 250, 4, 30, 12, 2, [("1 plate", 120)]),
    ("Pani Puri (6 pcs)", "Indian Snacks", "veg", 220, 4, 35, 7, 2, [("6 pieces", 120)]),
    ("Murukku", "Indian Snacks", "veg", 480, 8, 55, 26, 3, [("5 pieces", 40)]),
    ("Namkeen Mixture", "Indian Snacks", "veg", 480, 12, 50, 26, 5, [("1 small bowl", 30)]),

    # Indian Sweets
    ("Gulab Jamun", "Indian Sweets", "veg", 330, 4, 45, 15, 0.5, [("1 piece", 40)]),
    ("Jalebi", "Indian Sweets", "veg", 350, 2, 55, 14, 0.3, [("2 pieces", 50)]),
    ("Ladoo (besan)", "Indian Sweets", "veg", 430, 8, 50, 22, 2, [("1 piece", 40)]),
    ("Gajar Halwa", "Indian Sweets", "veg", 220, 4, 25, 11, 1.5, [("1 katori", 100)]),
    ("Suji Halwa", "Indian Sweets", "veg", 260, 3, 35, 12, 1, [("1 katori", 100)]),
    ("Kheer", "Indian Sweets", "veg", 150, 4, 22, 5, 0.3, [("1 katori", 150)]),
    ("Barfi", "Indian Sweets", "veg", 400, 7, 45, 21, 0.5, [("1 piece", 30)]),

    # Indian Beverages
    ("Chai (with sugar & milk)", "Indian Beverages", "veg", 60, 1.5, 8, 2.5, 0, [("1 cup", 150)]),
    ("Chai (no sugar)", "Indian Beverages", "veg", 35, 1.5, 3, 2, 0, [("1 cup", 150)]),
    ("Filter Coffee (with sugar)", "Indian Beverages", "veg", 55, 1.3, 7, 2, 0, [("1 cup", 150)]),
    ("Lassi (sweet)", "Indian Beverages", "veg", 90, 3, 12, 3, 0, [("1 glass", 250)]),
    ("Nimbu Paani (sweet)", "Indian Beverages", "veg", 30, 0, 7, 0, 0, [("1 glass", 250)]),
    ("Coconut Water", "Indian Beverages", "veg", 19, 0.7, 3.7, 0.2, 1.1, [("1 glass", 250)]),

    # Fruits & misc (Indian side)
    ("Banana", "Fruits & Nuts", "veg", 89, 1.1, 23, 0.3, 2.6, [("1 medium", 120)]),
    ("Mango", "Fruits & Nuts", "veg", 60, 0.8, 15, 0.4, 1.6, [("1 medium", 200)]),
    ("Guava", "Fruits & Nuts", "veg", 68, 2.6, 14, 1, 5.4, [("1 medium", 100)]),
    ("Apple", "Fruits & Nuts", "veg", 52, 0.3, 14, 0.2, 2.4, [("1 medium", 150)]),
    ("Papad (roasted)", "Indian Dairy & Sides", "veg", 350, 20, 50, 5, 8, [("1 piece", 10)]),
    ("Pickle / Achar", "Indian Dairy & Sides", "veg", 300, 1, 15, 28, 2, [("1 tbsp", 15)]),
    ("Mint-Coriander Chutney", "Indian Dairy & Sides", "veg", 70, 2, 8, 3.5, 2, [("1 tbsp", 15)]),

    # Western Breakfast
    ("Oats / Oatmeal (plain)", "Western Breakfast", "veg", 68, 2.4, 12, 1.4, 1.7, [("1 bowl", 200)]),
    ("Cornflakes with Milk", "Western Breakfast", "veg", 130, 3, 22, 2.5, 1.5, [("1 bowl", 180)]),
    ("Muesli", "Western Breakfast", "veg", 350, 8, 65, 6, 8, [("1 bowl", 80)]),
    ("Bread White (slice)", "Western Breakfast", "veg", 265, 9, 49, 3.2, 2.7, [("1 slice", 30)]),
    ("Bread Brown / Multigrain (slice)", "Western Breakfast", "veg", 250, 11, 42, 3.5, 6, [("1 slice", 30)]),
    ("Toast with Butter", "Western Breakfast", "veg", 310, 8, 42, 12, 2.5, [("1 slice", 35)]),
    ("Omelette (plain, 2 egg)", "Western Breakfast", "egg", 190, 13, 1.5, 15, 0, [("1 serving", 120)]),
    ("Boiled Egg", "Western Breakfast", "egg", 155, 13, 1.1, 11, 0, [("1 egg", 50)]),
    ("Scrambled Eggs", "Western Breakfast", "egg", 170, 12, 2, 13, 0, [("2 eggs serving", 130)]),
    ("Pancakes (plain, with syrup)", "Western Breakfast", "veg", 230, 5, 38, 6, 1, [("2 pancakes", 140)]),
    ("Waffles", "Western Breakfast", "veg", 290, 6, 40, 11, 1.5, [("1 waffle", 75)]),
    ("Peanut Butter", "Western Breakfast", "veg", 590, 25, 20, 50, 6, [("1 tbsp", 16)]),
    ("Jam", "Western Breakfast", "veg", 250, 0.3, 65, 0.1, 1, [("1 tbsp", 20)]),
    ("Granola Bar", "Western Breakfast", "veg", 470, 8, 60, 20, 5, [("1 bar", 35)]),

    # Western Mains (simple)
    ("Pasta White Sauce", "Western Mains", "veg", 160, 5, 20, 6, 1.5, [("1 plate", 250)]),
    ("Pasta Red Sauce", "Western Mains", "veg", 140, 4.5, 22, 3.5, 2, [("1 plate", 250)]),
    ("Pizza (cheese, regular crust)", "Western Mains", "veg", 270, 11, 33, 10, 2, [("1 slice", 110)]),
    ("Burger (veg)", "Western Mains", "veg", 260, 7, 33, 10, 2.5, [("1 burger", 180)]),
    ("Sandwich Veg", "Western Mains", "veg", 220, 6, 30, 8, 2.5, [("1 sandwich", 150)]),
    ("Sandwich Egg", "Western Mains", "egg", 235, 10, 24, 11, 2, [("1 sandwich", 150)]),
    ("Fried Rice (veg)", "Western Mains", "veg", 175, 3.5, 25, 6, 1.5, [("1 plate", 250)]),
    ("Noodles (Hakka veg)", "Western Mains", "veg", 165, 4, 25, 5, 1.5, [("1 plate", 250)]),
    ("Grilled Chicken Breast", "Western Mains", "nonveg", 165, 31, 0, 3.6, 0, [("1 piece", 150)]),
    ("Mashed Potato", "Western Mains", "veg", 105, 2, 17, 3.5, 1.5, [("1 katori", 150)]),
    ("Roasted Veggies", "Western Mains", "veg", 100, 2, 14, 4, 3, [("1 bowl", 150)]),

    # Salads & Soups
    ("Garden Salad", "Salads & Soups", "veg", 25, 1, 4, 0.3, 1.5, [("1 bowl", 150)]),
    ("Caesar Salad (with dressing)", "Salads & Soups", "veg", 150, 4, 6, 13, 1.5, [("1 bowl", 200)]),
    ("Greek Salad", "Salads & Soups", "veg", 110, 3, 6, 8, 2, [("1 bowl", 200)]),
    ("Coleslaw", "Salads & Soups", "veg", 150, 1, 10, 12, 1.5, [("1 bowl", 150)]),
    ("Tomato Soup", "Salads & Soups", "veg", 40, 1, 7, 1, 1, [("1 bowl", 250)]),
    ("Sweet Corn Soup", "Salads & Soups", "veg", 60, 1.5, 11, 1.5, 1, [("1 bowl", 250)]),
    ("Minestrone Soup", "Salads & Soups", "veg", 45, 2, 8, 1, 2, [("1 bowl", 250)]),

    # Western Snacks
    ("French Fries", "Western Snacks", "veg", 320, 3.5, 42, 15, 3.5, [("1 regular serving", 120)]),
    ("Nachos with Cheese", "Western Snacks", "veg", 340, 8, 38, 18, 3, [("1 plate", 150)]),
    ("Potato Chips", "Western Snacks", "veg", 540, 6, 53, 35, 4, [("1 small pack", 30)]),
    ("Popcorn (salted)", "Western Snacks", "veg", 380, 11, 60, 15, 10, [("1 bowl", 30)]),
    ("Cookies", "Western Snacks", "veg", 480, 5, 65, 22, 2, [("2 cookies", 30)]),
    ("Muffin", "Western Snacks", "veg", 380, 5, 50, 18, 1.5, [("1 muffin", 80)]),
    ("Croissant", "Western Snacks", "veg", 410, 8, 45, 22, 2, [("1 croissant", 60)]),
    ("Protein Bar", "Western Snacks", "veg", 380, 25, 40, 12, 5, [("1 bar", 60)]),

    # Western Dairy & Spreads
    ("Cheddar Cheese", "Western Dairy & Spreads", "veg", 400, 25, 1.3, 33, 0, [("1 slice", 20)]),
    ("Mozzarella Cheese", "Western Dairy & Spreads", "veg", 280, 28, 2.2, 17, 0, [("1/4 cup shredded", 30)]),
    ("Mayonnaise", "Western Dairy & Spreads", "veg", 680, 1, 2, 75, 0, [("1 tbsp", 15)]),
    ("Ketchup", "Western Dairy & Spreads", "veg", 100, 1, 26, 0.1, 0.3, [("1 tbsp", 17)]),
    ("Salad Dressing (ranch)", "Western Dairy & Spreads", "veg", 450, 1, 6, 47, 0, [("1 tbsp", 15)]),

    # Western Sweets
    ("Chocolate Cake", "Western Sweets", "veg", 370, 5, 50, 17, 2, [("1 slice", 90)]),
    ("Brownie", "Western Sweets", "veg", 460, 5, 52, 26, 2, [("1 piece", 60)]),
    ("Ice Cream (vanilla)", "Western Sweets", "veg", 210, 3.5, 24, 11, 0, [("1 scoop", 60)]),
    ("Chocolate Bar", "Western Sweets", "veg", 545, 5, 59, 31, 3.5, [("1 bar", 40)]),
    ("Donut", "Western Sweets", "veg", 450, 5, 51, 25, 1.5, [("1 donut", 70)]),
    ("Cheesecake", "Western Sweets", "veg", 320, 5, 26, 22, 0.5, [("1 slice", 100)]),

    # Western Beverages
    ("Cappuccino", "Western Beverages", "veg", 60, 3, 5, 3, 0, [("1 cup", 180)]),
    ("Latte", "Western Beverages", "veg", 55, 3, 5, 2.3, 0, [("1 cup", 240)]),
    ("Black Coffee", "Western Beverages", "veg", 2, 0.1, 0.3, 0, 0, [("1 cup", 150)]),
    ("Protein Shake", "Western Beverages", "veg", 100, 12, 6, 2, 0.5, [("1 scoop + milk", 300)]),
    ("Smoothie (fruit)", "Western Beverages", "veg", 90, 1.5, 20, 0.5, 1.5, [("1 glass", 300)]),
    ("Soft Drink (cola)", "Western Beverages", "veg", 42, 0, 10.6, 0, 0, [("1 can", 330)]),
    ("Energy Drink", "Western Beverages", "veg", 45, 0, 11, 0, 0, [("1 can", 250)]),
    ("Packaged Fruit Juice", "Western Beverages", "veg", 45, 0.3, 11, 0.1, 0.2, [("1 glass", 250)]),

    # Fruits & Nuts (Western side)
    ("Orange", "Fruits & Nuts", "veg", 47, 0.9, 12, 0.1, 2.4, [("1 medium", 150)]),
    ("Kiwi", "Fruits & Nuts", "veg", 61, 1.1, 15, 0.5, 3, [("1 medium", 75)]),
    ("Avocado", "Fruits & Nuts", "veg", 160, 2, 9, 15, 7, [("1/2 fruit", 100)]),
    ("Berries (mixed)", "Fruits & Nuts", "veg", 50, 0.8, 12, 0.3, 3, [("1 cup", 120)]),
    ("Almonds", "Fruits & Nuts", "veg", 579, 21, 22, 50, 12.5, [("10 almonds", 12)]),
    ("Walnuts", "Fruits & Nuts", "veg", 654, 15, 14, 65, 6.7, [("5 halves", 15)]),
    ("Cashews", "Fruits & Nuts", "veg", 553, 18, 30, 44, 3.3, [("10 cashews", 15)]),
    ("Dry Fruits Mix (raisins/dates)", "Fruits & Nuts", "veg", 300, 2.5, 75, 0.5, 5, [("1 tbsp", 15)]),
]

# Composite dishes: dish name, category, diet_type,
# base(gravy) per100g: cal, protein, carbs, fat, fiber
# component name + per100g: cal, protein, carbs, fat
# default_component_grams, default_total_grams, units
COMPOSITE_FOODS = [
    dict(
        name="Chicken Curry", category="Indian Non-Veg", diet_type="nonveg",
        base=(90, 2, 6, 6, 1), component_name="Chicken",
        component=(220, 27, 2, 11), default_component_grams=150, default_total_grams=250,
        units=[("1 katori (approx 150g chicken)", 250)],
    ),
    dict(
        name="Egg Curry", category="Indian Non-Veg", diet_type="egg",
        base=(90, 2, 6, 6, 1), component_name="Egg",
        component=(155, 13, 1.1, 11), default_component_grams=100, default_total_grams=200,
        units=[("1 katori (approx 2 eggs)", 200)],
    ),
    dict(
        name="Fish Curry", category="Indian Non-Veg", diet_type="nonveg",
        base=(85, 2, 5, 6, 1), component_name="Fish",
        component=(140, 22, 0, 5), default_component_grams=150, default_total_grams=250,
        units=[("1 katori (approx 150g fish)", 250)],
    ),
    dict(
        name="Mutton Curry", category="Indian Non-Veg", diet_type="nonveg",
        base=(100, 2, 5, 7, 1), component_name="Mutton",
        component=(250, 25, 0, 17), default_component_grams=150, default_total_grams=250,
        units=[("1 katori (approx 150g mutton)", 250)],
    ),
    dict(
        name="Keema (minced meat curry)", category="Indian Non-Veg", diet_type="nonveg",
        base=(100, 3, 5, 7, 1), component_name="Minced meat",
        component=(240, 22, 1, 16), default_component_grams=120, default_total_grams=200,
        units=[("1 katori (approx 120g mince)", 200)],
    ),
    dict(
        name="Palak Paneer", category="Indian Sabzi", diet_type="veg",
        base=(70, 3, 6, 4, 2.5), component_name="Paneer",
        component=(265, 18, 1.2, 21), default_component_grams=60, default_total_grams=180,
        units=[("1 katori (approx 60g paneer)", 180)],
    ),
    dict(
        name="Paneer Butter Masala", category="Indian Sabzi", diet_type="veg",
        base=(130, 2, 8, 10, 1), component_name="Paneer",
        component=(265, 18, 1.2, 21), default_component_grams=70, default_total_grams=200,
        units=[("1 katori (approx 70g paneer)", 200)],
    ),
]


def seed(db):
    for (name, category, diet_type, cal, protein, carbs, fat, fiber, units) in SIMPLE_FOODS:
        f = Food(
            name=name, category=category, diet_type=diet_type,
            cal_per_100g=cal, protein_per_100g=protein, carbs_per_100g=carbs,
            fat_per_100g=fat, fiber_per_100g=fiber,
            has_component=False, is_custom=False,
        )
        f.units = [{"label": lbl, "grams": g} for (lbl, g) in units]
        db.session.add(f)

    for d in COMPOSITE_FOODS:
        base_cal, base_p, base_c, base_f, base_fib = d["base"]
        comp_cal, comp_p, comp_c, comp_f = d["component"]
        f = Food(
            name=d["name"], category=d["category"], diet_type=d["diet_type"],
            # cal_per_100g etc act as a fallback "as-is" figure using default proportions
            cal_per_100g=round((d["default_component_grams"] * comp_cal + (d["default_total_grams"] - d["default_component_grams"]) * base_cal) / d["default_total_grams"], 1),
            protein_per_100g=round((d["default_component_grams"] * comp_p + (d["default_total_grams"] - d["default_component_grams"]) * base_p) / d["default_total_grams"], 1),
            carbs_per_100g=round((d["default_component_grams"] * comp_c + (d["default_total_grams"] - d["default_component_grams"]) * base_c) / d["default_total_grams"], 1),
            fat_per_100g=round((d["default_component_grams"] * comp_f + (d["default_total_grams"] - d["default_component_grams"]) * base_f) / d["default_total_grams"], 1),
            fiber_per_100g=base_fib,
            has_component=True,
            component_name=d["component_name"],
            component_cal_per_100g=comp_cal, component_protein_per_100g=comp_p,
            component_carbs_per_100g=comp_c, component_fat_per_100g=comp_f,
            base_cal_per_100g=base_cal, base_protein_per_100g=base_p,
            base_carbs_per_100g=base_c, base_fat_per_100g=base_f,
            default_component_grams=d["default_component_grams"],
            default_total_grams=d["default_total_grams"],
            is_custom=False,
        )
        f.units = [{"label": lbl, "grams": g} for (lbl, g) in d["units"]]
        db.session.add(f)

    db.session.commit()
    print(f"Seeded {len(SIMPLE_FOODS) + len(COMPOSITE_FOODS)} food items.")
