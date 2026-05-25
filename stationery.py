# =============================================================================
# stationery.py
# -----------------------------------------------------------------------------
# Purpose  : Helper module for the Stationery Inventory Management System.
#            Defines the StationeryItem class and a standalone function used
#            to calculate the total price of a stationery item.
#
# Usage    : This module is imported by main.py. It is NOT meant to be run
#            directly. Keeping this logic in a separate file follows the
#            single-responsibility principle — business logic lives here,
#            while the user interface lives in main.py.
#
# Requires : Python 3.0+
# =============================================================================


# =============================================================================
# CLASS: StationeryItem
# =============================================================================
# A class is a blueprint for creating objects. Here, each StationeryItem
# object represents one product row in the inventory (e.g. "Pen", qty 200,
# $1.20 each). Grouping related data and behaviour into a class makes the
# code easier to read, reuse, and maintain.
# =============================================================================

class StationeryItem:
    """Represents a single stationery product in the inventory."""

    # -------------------------------------------------------------------------
    # __init__ (Constructor)
    # -------------------------------------------------------------------------
    # Called automatically whenever a new StationeryItem object is created,
    # e.g.:  item = StationeryItem("Pen", 200, 1.20)
    #
    # Parameters:
    #   self     - Reference to the object being created (Python requires this
    #              as the first parameter of every method).
    #   name     - str  : The product name, e.g. "Pen".
    #   quantity - int  : Number of units currently in stock.
    #   price    - float: Unit selling price in dollars.
    #
    # The constructor stores each argument as an instance attribute (self.xxx)
    # so that other methods and external code can access them later.
    # It also immediately calculates total_price by calling the standalone
    # helper function, so total_price is always kept in sync.
    # -------------------------------------------------------------------------
    def __init__(self, name: str, quantity: int, price: float):
        self.name        = name      # Product name
        self.quantity    = quantity  # Current stock level
        self.price       = price     # Unit price ($)

        # Calculate total value of this item's stock on creation.
        # We delegate the maths to calculate_total_price() so the formula
        # is defined in exactly one place (DRY principle).
        self.total_price = calculate_total_price(quantity, price)

    # -------------------------------------------------------------------------
    # update()
    # -------------------------------------------------------------------------
    # Allows one or more fields to be changed after the object is created.
    # All parameters are optional (default = None). If a parameter is not
    # supplied (or is None), the corresponding attribute is left unchanged.
    #
    # After updating any field, total_price is recalculated automatically so
    # it is always consistent with the current quantity and price — the caller
    # never has to remember to do this manually.
    #
    # Example usage:
    #   item.update(quantity=180)                    # only qty changes
    #   item.update(name="Ball Pen", price=1.50)     # name + price change
    # -------------------------------------------------------------------------
    def update(self, name: str = None, quantity: int = None, price: float = None):
        # Only overwrite an attribute if a new value was explicitly passed in
        if name is not None:
            self.name = name

        if quantity is not None:
            self.quantity = quantity

        if price is not None:
            self.price = price

        # Recalculate total_price using the (possibly updated) quantity & price
        self.total_price = calculate_total_price(self.quantity, self.price)

    # -------------------------------------------------------------------------
    # to_dict()
    # -------------------------------------------------------------------------
    # Returns the item's data as a plain Python dictionary. This is useful
    # when writing rows to a CSV file (csv.DictWriter expects dictionaries)
    # or when printing structured output.
    #
    # round(..., 2) ensures monetary values are stored with exactly 2 decimal
    # places, preventing floating-point artefacts like 0.30000000000000004.
    # -------------------------------------------------------------------------
    def to_dict(self) -> dict:
        """Return item data as a dictionary with clean decimal formatting."""
        return {
            "Name"           : self.name,
            "Quantity"       : self.quantity,
            "Price($)"       : round(self.price, 2),
            "Total Price($)" : round(self.total_price, 2),
        }

    # -------------------------------------------------------------------------
    # __repr__()
    # -------------------------------------------------------------------------
    # A special (dunder) method that returns a developer-friendly string
    # representation of the object. Python calls this automatically when you
    # print() or inspect an object in a REPL.
    #
    # Example output:
    #   StationeryItem(name='Pen', quantity=200, price=1.2, total_price=240.0)
    # -------------------------------------------------------------------------
    def __repr__(self):
        return (
            f"StationeryItem(name={self.name!r}, quantity={self.quantity}, "
            f"price={self.price}, total_price={self.total_price})"
        )


# =============================================================================
# STANDALONE FUNCTION: calculate_total_price
# =============================================================================
# Why have this as a separate function instead of just writing
# "quantity * price" inline?
#
#  1. The project brief explicitly requires a function that calculates and
#     returns the total price.
#  2. If the pricing formula ever changes (e.g. adding tax), there is only
#     ONE place in the code to update it.
#  3. It makes unit-testing straightforward — call the function with known
#     inputs and verify the output.
#
# Parameters:
#   quantity - int   : Number of units.
#   price    - float : Unit price in dollars.
#
# Returns:
#   float : Total value (quantity x price), rounded to 2 decimal places.
# =============================================================================

def calculate_total_price(quantity: int, price: float) -> float:
    """Calculate and return total price = quantity x unit price."""
    return round(quantity * price, 2)
