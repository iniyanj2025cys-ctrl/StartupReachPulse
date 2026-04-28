import mongoengine as me
from datetime import datetime


class Feedback(me.Document):
    pitch_request_id  = me.StringField(required=True)
    startup_username  = me.StringField(required=True)
    business_username = me.StringField(required=True)
    startup_name      = me.StringField(required=True)
    business_name     = me.StringField(required=True)
    interested        = me.BooleanField()
    rating            = me.IntField(min_value=1, max_value=5)
    rejection_reason  = me.StringField()
    suggestions       = me.StringField()
    comments          = me.StringField()
    purpose_response  = me.StringField()
    category          = me.StringField()
    created_at        = me.DateTimeField(default=datetime.now)

    meta = {'collection': 'feedbacks'}