ItemsInCart = 0  # Variable global


def add_to_cart(items_to_add):
    global ItemsInCart  # Avisamos a la función que usaremos la variable de afuera

    if items_to_add < 1:
        raise Exception("Cannot add a negative number of items.")

    # Sumamos los nuevos ítems al total actual
    ItemsInCart += items_to_add

    if ItemsInCart > 5:
        raise Exception("Cart limit exceeded.")

    print("{} items added. Total in cart: {}".format(items_to_add, ItemsInCart))


try:
    add_to_cart(2)  # Esto funciona (Total: 2)
    add_to_cart(-1)  # Esto debería lanzar el error de límite (2 + 4 = 6)
except Exception as e:
    print(e)