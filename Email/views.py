from django.shortcuts import render
from .forms import *
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail

# Create your views here.

# def email_view(request):
#     form = EmailForm(request.POST or None)
#     if form.is_valid():
#         print(form.cleaned_data)
#     context = {
#             'form': form,
#     }
#     return render(request, "email_template.html", context)

@login_required
def email_view(request):
    # This check ensures the user is logged in

    if request.method == 'POST':
        # If the form is submitted
        form = EmailForm(request.POST)
        if form.is_valid():
            # Get the form data
            recipient_email = form.cleaned_data['recipient_email']
            subject = form.cleaned_data['subject']
            body = form.cleaned_data['body']

            # The sender's email is taken directly from the logged-in user
            sender_email = request.user.email

            # Use Django's send_mail function to send the email
            try:
                send_mail(
                    subject,  # The email subject
                    body,  # The body of the email
                    sender_email,  # The "From" address
                    [recipient_email],  # A list of recipient email addresses
                    fail_silently=False,  # Set to False to raise an exception if sending fails
                )
                # Redirect to a success page or display a success message
                return render(request, 'success.html', {'form': form, 'success': 'Email sent successfully!'})

            except Exception as e:
                # Handle any errors during email sending
                # You can log the error or add an error message to the form
                print(f"Error sending email: {e}")
                # You might want to add a message to the user here
                return render(request, 'error.html', {'form': form, 'error': 'Failed to send email.'})

    else:
        # If it's a GET request (when the user first visits the page)
        # We pre-fill the form with the user's email
        initial_data = {
            'sender_email': request.user.email
        }
        form = EmailForm(initial=initial_data)

    context = {
        'form': form
    }

    return render(request, 'email_template.html', context)

