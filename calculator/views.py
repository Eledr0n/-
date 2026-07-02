from django.shortcuts import render

DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 300,
        'сыр, г': 50,
        'сливочное масло, г': 30,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },
}


def recipe_view(request, dish):
    recipe = DATA.get(dish)

    if recipe is None:
        return render(request, 'calculator/recipe.html', {
            'error': f'Рецепт "{dish}" не найден. Доступные рецепты: {", ".join(DATA.keys())}'
        }, status=404)

    servings = request.GET.get('servings', '1')

    try:
        servings = int(servings)
        if servings < 1:
            servings = 1
    except (ValueError, TypeError):
        servings = 1

    scaled_recipe = {}
    for ingredient, amount in recipe.items():
        scaled_recipe[ingredient] = amount * servings

    context = {
        'recipe': scaled_recipe,
        'dish': dish,
        'servings': servings,
    }

    return render(request, 'calculator/recipe.html', context)