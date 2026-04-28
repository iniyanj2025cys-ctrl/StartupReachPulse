import mongoengine as me
from datetime import datetime


class PitchRequest(me.Document):
    startup_username    = me.StringField(required=True)
    startup_name        = me.StringField(required=True)
    business_username   = me.StringField(required=True)
    business_name       = me.StringField(required=True)
    product_name        = me.StringField(required=True)
    product_description = me.StringField(required=True)
    purpose             = me.StringField(required=True)
    preferred_date      = me.StringField()
    preferred_time      = me.StringField()
    meeting_type        = me.StringField()
    special_message     = me.StringField()
    status              = me.StringField(default='pending')
    created_at          = me.DateTimeField(default=datetime.now)
    updated_at          = me.DateTimeField(default=datetime.now)

    meta = {'collection': 'pitch_requests'}


class Meeting(me.Document):
    pitch_request_id  = me.StringField(required=True)
    startup_username  = me.StringField(required=True)
    business_username = me.StringField(required=True)
    startup_name      = me.StringField(required=True)
    business_name     = me.StringField(required=True)
    meeting_date      = me.StringField(required=True)
    meeting_time      = me.StringField(required=True)
    meeting_type      = me.StringField()
    meeting_link      = me.StringField()
    meeting_location  = me.StringField()
    status            = me.StringField(default='upcoming')
    created_at        = me.DateTimeField(default=datetime.now)

    meta = {'collection': 'meetings'}