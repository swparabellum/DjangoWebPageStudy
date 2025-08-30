from django import forms
from world.models import UserList

class UserListForm(forms.ModelForm):
    class Meta:
        model = UserList
        fields = ['name', 'email']