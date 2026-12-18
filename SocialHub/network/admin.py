from django.contrib import admin
from .models import Profile,Post,Comment,Follow
admin.site.register([Profile,Post,Comment,Follow])
