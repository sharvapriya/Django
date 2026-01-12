from django.forms import ModelForm
from .models import first_table
class ProjectForm(ModelForm):
    class Meta:                # -- meta is used to create from existing model
        model=first_table
        fields='__all__'       # -- all is used to take all fields. It can also be customized.
