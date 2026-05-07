import json, os

path = os.path.dirname(os.path.abspath(__file__))
resipesFilePath = os.path.join(path, "recipes.json")
indent = 4
stack = 64

if (os.path.isfile(resipesFilePath)):
    with open(resipesFilePath, 'r') as f:
        recipes = json.load(f)
        f.close()
else:
    recipes  = {"prudentium" : {"inferium":4}}

def save():
    with open(resipesFilePath, 'w') as f:
        f.write(json.dumps(recipes, indent=indent))
        f.close()

def show():
    print(json.dumps(recipes, indent=indent))

def add(product, **recipe):
    if product not in recipes: recipes[product] = {}
    recipes[product] |= recipe
    save()

def remove(product, ele='', delete=False):
    if not ele: recipes.pop(product)
    elif ele in recipes[product]:
        recipes[product].pop(ele)
    if delete: save()

def getRecipe(prod, amt=1, deapth=10000):
    def addItem(rec, dic, amt):
        for item in dic.keys():
            if item in rec: rec[item] += dic[item] * amt
            else: rec[item] = dic[item] * amt
    recipe = {}
    for item in recipes[prod].keys():
        if item in recipes and deapth > 0:
            addItem(recipe, getRecipe(item, recipes[prod][item], deapth-1), amt)
        else:
            addItem(recipe, {item: recipes[prod][item]}, amt)
    return recipe

def get(prod, amt=1, deapth=10000):
    recipe = getRecipe(prod.lower(), amt, deapth)
    print(recipe)
    for item in recipe.keys():
        if recipe[item] <= stack: print(f"{item} = {recipe[item]}")
        else: print(f"{item} = {recipe[item]//stack} stacks + {recipe[item]%stack}")

def main():
    while True:
        cmd = input(">>> ")
        if cmd.strip().lower() == "quit": break
        exec(cmd)

# def main():
#     print(f"casing : {294//64} stacks + {294%64}")
main()