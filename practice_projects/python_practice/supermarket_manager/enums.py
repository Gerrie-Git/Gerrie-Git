from enum import Enum, IntEnum

# Step 1 — Set up Enums
# Define Category (FRESH, BAKERY, DAIRY, FROZEN, DRINKS, SNACKS) with a vat_rate property and aisle property. Define StockStatus (IN_STOCK, LOW_STOCK, OUT_OF_STOCK) with a label property. Define PaymentMethod (CASH, CARD, CONTACTLESS) with an accepted_limit property. Define DiscountType (NONE, PERCENTAGE, BUY_ONE_GET_ONE, MEAL_DEAL) with a calculate method.

class Category(Enum):
    FRESH = "fresh"
    BAKERY = "bakery"
    DAIRY = "dairy"
    FROZEN = "frozen"
    DRINKS = "drinks"
    SNACKS = "snacks"

    @property
    def vat_rate(self):
        return {Category.FRESH: 0.1,
                Category.BAKERY: 0.11,
                Category.DAIRY: 0.15,
                Category.FROZEN: 0.18,
                Category.DRINKS: 0.05,
                Category.SNACKS: 0.2
        }[self]

    @property
    def aisle(self):
        return {Category.FRESH: 1,
                Category.BAKERY: 2,
                Category.DAIRY: 3,
                Category.FROZEN: 4,
                Category.DRINKS: 5,
                Category.SNACKS: 6
        }[self]

