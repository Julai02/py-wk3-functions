"""function to calculate discountsthe functions allows 2 parametres"""
#code block
def calculate_discount(price,discount_percent):
    if discount_percent >=20 :
        discount_price= price - (discount_percent/100*price)

    else :
        discount_price=price
    return print(f"The discounted price is {discount_price}")


#promt to get price and discount percent from user
price = float(input("Enter the orignal price of the item:"))
discount_percent =float(input("Enter the Discount percent:"))

calculate_discount (price,discount_percent)


