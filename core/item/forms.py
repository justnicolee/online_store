from django import forms

from .models import Item


class NewItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ('category', 'name', 'price', 'description', 'image', 'is_sold')


        widgets = {
            'category' : forms.Select(attrs={
                'class': 'w-full rounded-xl p-2 bg-white'
            }),
            'name' : forms.TextInput(attrs={
                'class': 'w-full rounded-xl p-2 bg-white'
            }),
            'price' : forms.TextInput(attrs={
                'class': 'w-full rounded-xl p-2 bg-white'
            }),
            'description' : forms.Textarea(attrs={
                'class': 'w-full rounded-xl p-2 bg-white'
            }),
            'image' : forms.FileInput(attrs={
                'class': 'w-full rounded-xl p-2 bg-white'
            }),
            'is_sold' : forms.CheckboxInput(attrs={
                'class': 'w-full rounded-xl p-2 bg-white'
            })
        }


class EditItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ('category', 'name', 'price', 'description', 'image', 'is_sold')


        widgets = {
            'category' : forms.Select(attrs={
                'class': 'w-full rounded-xl p-2 bg-white'
            }),
            'name' : forms.TextInput(attrs={
                'class': 'w-full rounded-xl p-2 bg-white'
            }),
            'price' : forms.TextInput(attrs={
                'class': 'w-full rounded-xl p-2 bg-white'
            }),
            'description' : forms.Textarea(attrs={
                'class': 'w-full rounded-xl p-2 bg-white'
            }),
            'image' : forms.FileInput(attrs={
                'class': 'w-full rounded-xl p-2 bg-white'
            }),
            'is_sold' : forms.CheckboxInput(attrs={
                'class': 'w-full rounded-xl p-2 bg-white'
            })
        }
