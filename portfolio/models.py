from django.db import models


class Home(models.Model):
    name = models.CharField(max_length=30)
    job = models.CharField(max_length=100)
    photo = models.ImageField(blank=True, upload_to='photo/')

    def __str__(self):
        return self.name


class About(models.Model):
    title = models.CharField(max_length=50)
    work = models.CharField(max_length=70, default="")
    birth_date = models.DateField()
    website = models.URLField(null=True)
    phone = models.CharField(max_length=20)
    live_place = models.TextField()
    age = models.IntegerField()
    degree = models.TextField()
    email = models.EmailField()
    freelance = models.TextField()
    photo = models.ImageField(blank=True, upload_to='photo/')
    about1 = models.TextField()
    about2 = models.TextField()

    def __str__(self):
        return self.title


class Resume(models.Model):
    title = models.CharField(max_length=50)
    sumary = models.TextField()
    sumary_title = models.CharField(max_length=50, default="")
    education = models.TextField()
    education_title = models.CharField(max_length=50, default="")
    proffes = models.TextField(verbose_name='professional_exprience')
    proffes_title = models.CharField(max_length=50, default="")
    year = models.CharField(max_length=25, default="")

    def __str__(self):
        return self.title

class Category_portfolio(models.Model):
    title = models.CharField(max_length=50, null=True)

    def __str__(self):
        return self.title


class Portfolio(models.Model):
    title = models.CharField(max_length=50)
    category = models.ForeignKey(Category_portfolio, on_delete=models.CASCADE)
    photo = models.ImageField(blank=True, upload_to='photo/')
    content = models.CharField(max_length=255)
    article_content = models.TextField()
    link = models.URLField(default="")

    def __str__(self):
        return self.title

class Portfolio_info(models.Model):
    title = models.CharField(max_length=50)
    text = models.TextField()

class Skill(models.Model):
    name = models.CharField(max_length=100)
    percentage = models.IntegerField(default=0)  

    def __str__(self):
        return self.name

class ContactInfo(models.Model):
    title = models.CharField(max_length=50)
    text = models.TextField()
    address = models.TextField(default="")
    address_title = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=50, default="")
    email = models.EmailField(default="")
    phone_number_title = models.CharField(max_length=50)   
    email_title = models.CharField(max_length=50)
    map_url = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.subject}"


class SocialMedia(models.Model):
    x = models.URLField(blank=True)
    facebook = models.URLField(blank=True)
    instagram = models.URLField(blank=True)
    telegram = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)

    def __str__(self):
        return "Linklar"

class Profile(models.Model):
    photo = models.ImageField(blank=True, upload_to='photo/')

    def __str__(self):
        return "Profile rasm"