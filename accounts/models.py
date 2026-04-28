from django.contrib.auth.models import AbstractUser
from django.db import models
import mongoengine as me


class CustomUser(AbstractUser):
    USER_TYPE_CHOICES = (
        ('startup', 'Startup Owner'),
        ('business', 'Small Business Owner'),
    )
    user_type  = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, default='startup')
    phone      = models.CharField(max_length=15, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.username} ({self.user_type})"


class StartupProfile(me.Document):
    username            = me.StringField(required=True)
    startup_name        = me.StringField(default='')
    industry            = me.StringField(default='')
    location            = me.StringField(default='')
    description         = me.StringField(default='')
    product_name        = me.StringField(default='')
    product_description = me.StringField(default='')
    target_market       = me.StringField(default='')
    stage               = me.StringField(default='')
    revenue_model       = me.StringField(default='')
    website             = me.StringField(default='')
    created_at          = me.DateTimeField()

    meta = {'collection': 'startup_profiles'}


class BusinessProfile(me.Document):
    username          = me.StringField(required=True)
    business_name     = me.StringField(default='')
    industry          = me.StringField(default='')
    location          = me.StringField(default='')
    business_type     = me.StringField(default='')
    business_size     = me.StringField(default='')
    years_in_business = me.StringField(default='')
    availability      = me.StringField(default='')
    preferences       = me.StringField(default='')
    description       = me.StringField(default='')
    website           = me.StringField(default='')
    created_at        = me.DateTimeField()

    meta = {'collection': 'business_profiles'}