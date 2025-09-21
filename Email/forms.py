from django import forms
from .models import Email

# class EmailForm(forms.Form):
#     email = forms.EmailField(widget=forms.EmailInput(attrs={
#         'class': 'form-control',
#         'placeholder': 'Enter your email'
#     }))
#     subject = forms.CharField(max_length=100, widget=forms.TextInput(attrs={
#         'class': 'form-control',
#         'placeholder': 'Enter the subject'
#     }))
#     message = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter your message'}))
#
#     cc_myself = forms.BooleanField(required=False, initial=False, widget=forms.CheckboxInput(attrs={
#         'class': 'form-check-input',
#     }))
#     attachment = forms.FileField(required=False, widget=forms.ClearableFileInput(attrs={
#         'class': 'form-control',
#     }))

class EmailForm(forms.Form):
    sender_email = forms.EmailField(label='From:', disabled=False)
    recipient_email = forms.EmailField(label='To:')
    subject = forms.CharField(max_length=1000, label='Subject:')
    body = forms.CharField(widget=forms.Textarea, label='Message:')

# class EmailForm(forms.ModelForm):
#     class Meta:
#         model = Email
#         fields = ['sender_email', 'recipient_email', 'subject', 'body']
#
#         widgets = {
#
#             'sender_email': forms.EmailInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Enter your email'
#             }),
#             'recipient_email': forms.EmailInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Enter recipient email'
#             }),
#             'subject': forms.TextInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Enter the subject'
#             }),
#             'body': forms.Textarea(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Enter your message'
#             }),
#         }