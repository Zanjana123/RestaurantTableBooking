from django.contrib.auth.models import User, models

class Restaurant(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='restaurants/')
    menu_image = models.ImageField(upload_to='menus/')

    def __str__(self):
        return self.name


class Table(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE)
    table_number = models.IntegerField()
    seats = models.IntegerField()

    def __str__(self):
        return f"Table {self.table_number} - {self.restaurant.name}"


class Reservation(models.Model):
    name = models.CharField(max_length=200)
    email= models.EmailField()
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    guests = models.IntegerField()
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    

    def __str__(self):
        return f"{self.name} - {self.restaurant.name}"

class Menu(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE)
    item_name = models.CharField(max_length=100)
    price = models.IntegerField()
    image = models.ImageField(upload_to='menu/')