# E-commerce Shopping Cart

Build a simple shopping cart for an online store.

The store has an inventory of products, each with a price and a qua
ntity in stock.
Customers can add products to a cart, change quantities, and see what they owe.

The application should support the following functionality:

- Create products with a name, price and stock quantity.
- Add a product to the cart.
- Remove a product from the cart.
- Update the quantity of a product in the cart.
- Calculate the cart total.

Starter code is in `cart_service.py`. Run it with:

```bash
python cart_service.py
```

Entities 
- item(self, item_id, name, descrpitoin="", price)
- items()
- cart()

key features
- Create products with a name, price and stock quantity.
- Add a product to the cart.
- Remove a product from the cart.
- Update the quantity of a product in the cart.
- Calculate the cart total.

key constrainst consideration 
- price associated with an item must be >0 and integer cents
- adding items only creates a new instance in our cart if it is not present in our cart, otherwise increment quatity 
- we should be bale to make sure that when adding items to a cart there is sufficient stock quantity 