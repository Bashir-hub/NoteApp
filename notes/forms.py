from django import forms
from .models import Notes


class NotesForm(forms.ModelForm):
    class Meta:
        model = Notes
        fields = ('title', 'text')
        widgets = {
            'title' : forms.TextInput(attrs={'class': 'form-control my-3'}),
            'text' :  forms.Textarea(attrs={'class': 'form-control my-3'}),
        }
        labels = {
            'text' : 'write your Thoughts'
        }
    # Here you are specifying the type of text to be entered in the title field, it must context a word 'Django'   
    
    #def clean_title(self):
     #   title = self.cleaned_data['title']
      #  if 'Django' not in title:
       #     raise forms.ValidationError('we only accept note about django')
        #return title
