def display_currency(coin):
    """Format a number as currency and display currency information."""
    print (f"""
           ============================
              Currency Information
           ============================
           code    -    💱:  {coin["code"]}
           Name    -    📛:  {coin["name"]}
           Rate    -    💵:  {coin["rate"]} GEL
           Quantity-    #️⃣ :  {coin["quantity"]}
           Valid From   🗓️ :  {coin["validFromDate"]}
           ============================
           {coin["quantity"], coin['code']} = {float(coin['rate']):,.4f} GEL
           ============================
           """)
