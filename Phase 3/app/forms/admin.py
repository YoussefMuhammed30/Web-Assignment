from django import forms 
from app.models import Task

class TaskForm(forms.ModelForm):
  class Meta:
      model = Task
      fields = ['name', 'description', 'Priority', 'assignee']

# class SearchForm(forms.Form):
#   search = forms.CharField(max_length=100, required=False)
#   search_by = forms.ChoiceField(choices=[('name', 'Name'), ('category', 'Category'), ('author', 'Author')], required=False)

#   def get_search_results(self):
#       if not self.is_valid():
#           return Book.objects.all()
      
#       search = self.cleaned_data.get('search')
#       search_by = self.cleaned_data.get('search_by')
      
#       if search and search_by:
#           return Book.objects.filter(**{search_by + '__icontains': search})
#       return Book.objects.all()
class SearchForm(forms.Form):
  search = forms.CharField(max_length=100, required=False)
  search_by = forms.ChoiceField(choices=[('name', 'Name'), ('category', 'Category'), ('author', 'Author')], required=False)

  def get_search_results(self):
      if not self.is_valid():
          return Task.objects.all()
      
      search = self.cleaned_data.get('search')
      search_by = self.cleaned_data.get('search_by')
      
      if search and search_by:
          return Task.objects.filter(**{search_by + '__icontains': search})
      return Task.objects.all()