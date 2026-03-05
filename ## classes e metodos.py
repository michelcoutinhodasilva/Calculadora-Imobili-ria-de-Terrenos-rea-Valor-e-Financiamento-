## classes e metodos
class price():
    def tax_insert(self, price, tax):
        return price + (price * tax)
    
    def pay_insert(self, price, pay):
        pass
    def order_insert (self, cod_client, products, total):
        return  {
            'cod_client': cod_client,
            'products': products,
            'total': total
        }
        return  

price1 = price()
print(price1.tax_insert(100, 0.1))

products = ("televisor", "radio", "celular")
price1.order_insert(1,products,price1.tax_insert(100, 0.1))
result = price1.order_insert(1,products,price1.tax_insert(100, 0.1))
print(result)

price2 = price()
products = input("insira o nome do item ")
value = float(input("insira o valor do item "))
taxa = float(input("insira a taxa do cartão "))
total = price2.tax_insert(value, taxa)


print (f"o seu produto é {products} e o valor total é {total}")


        


