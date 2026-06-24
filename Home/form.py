from django import forms
from.models import Booking

class BookingFrom(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['p_name','p_phone','p_email','doc_name','booking_date']