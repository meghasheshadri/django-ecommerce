from django.db import models
from django.contrib.auth.models import User




class Customer(models.Model):
	user = models.OneToOneField(User, null=True, blank=True, on_delete=models.CASCADE)
	name = models.CharField(max_length=200, null=True)
	email = models.CharField(max_length=200)

	def __str__(self):
		return self.name



# 1. Customer ↔ User (One-to-One)
# Meaning
# 	One Django User can have only one Customer profile.
# 	One Customer belongs to only one User.



class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=7,decimal_places=2)
    image = models.ImageField(null=True, blank=True)
    digital = models.BooleanField(default=False, null=True, blank=True)

    def __str__(self):
        return self.name

    @property
    def imageURL(self):
        try:
            url = self.image.url
        except:
            url = ''
        return url




class Order(models.Model):
	customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True)
	date_ordered = models.DateTimeField(auto_now_add=True)
	complete = models.BooleanField(default=False)
	transaction_id = models.CharField(max_length=100, null=True)
	
	# kindhadhi shipping ki if physical unte shipping true
	@property
	def shipping(self):
		shipping = False
		orderitems = self.orderitem_set.all()
		for i in orderitems:
			if i.product.digital == False:
				shipping = True
		return shipping

	@property
	def get_cart_total(self):
		# orderitems ki foreignkey undhi order tho ante orderitems lo multiple orders undochu i mean oka order ki multiple order item
		#  manam filter cheskodaniki ila kuda vaadochu em orderitem ki this order id undho ani self.orderitem_set.all()  idhi filter chesi isthadhi 

		orderims = self.orderitem_set.all()   
		total = sum([item.get_total for item in orderims])
		return total 
 
	@property
	def get_cart_items(self):
		orderitems = self.orderitem_set.all()
		total = sum([item.quantity for item in orderitems])
		return total

	def __str__(self):
		return str(self.id)
	



# 2. Order → Customer (Foreign Key)
# Meaning
# 	One Customer can place many Orders.
# 	Each Order belongs to one Customer.





# order item ki ippudu oka product multiple order items undochu inka oka order lo multiple order items undochu
class OrderItem(models.Model):
	product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)   
	order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True)
	quantity = models.IntegerField(default=0, null=True, blank=True)
	date_added = models.DateTimeField(auto_now_add=True)

	# for total  Calculating
	@property
	def get_total(self):
		total = self.product.price * self.quantity
		return total

# 3. OrderItem → Order (Foreign Key)
# Meaning
# 	One Product can appear in many OrderItems.
# 	Each OrderItem refers to one Product.

# oka customer ki different shipping address undochu multiple orders ki different shipping add thoni malli same ordeer
class ShippingAddress(models.Model):
	customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True)
	order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True)
	address = models.CharField(max_length=200, null=False)
	city = models.CharField(max_length=200, null=False)
	state = models.CharField(max_length=200, null=False)
	zipcode = models.CharField(max_length=200, null=False)
	date_added = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.address
	
# 5. ShippingAddress → Customer (Foreign Key)
# Meaning
# 	One Customer can have multiple Shipping Addresses.
# 	Each Shipping Address belongs to one Customer.
# 	Diagram


#?? kindhadhi doubt i think for non physical ki kuda 
# 6. ShippingAddress → Order (Foreign Key)
# Meaning
# Currently one Order can have multiple ShippingAddress records.
# One ShippingAddress belongs to one Order.





