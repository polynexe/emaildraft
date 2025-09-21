from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Message  # Import your new model
from imap_tools import MailBox, A  # Import the library
# import email
from .models import Message
from django.views.generic import DetailView

# Import settings for the IMAP credentials
from django.conf import settings


@login_required
class EmailDetailView(DetailView):
    model = Message
    template_name = 'email_detail.html'

@login_required
def fetch_emails_and_save_to_db(request):
    # Connect to the IMAP server
    with MailBox(
            settings.IMAP_HOST,
            port=settings.IMAP_PORT
    ).login(settings.IMAP_USER, settings.IMAP_PASSWORD) as mailbox: # The 'msg' object returned by imap-tools has attributes like from_name, from_email, subject, and text.
        # Fetch the last 10 unseen emails from the INBOX
        for msg in mailbox.fetch(A(all=True),limit=10, reverse=True):
            # Check if this email is already in our database to avoid duplicates
            # A better check would be by message-id, but we'll use a simple check for now
            if not Message.objects.filter(subject=msg.subject, from_email=msg.from_).exists():
                # Use a try-except block to handle cases where names might be missing
                # Correct the create function call with proper syntax and variables
                Message.objects.create(
                    uid=msg.uid,
                    # first_name=first_name, #based on the documentation of imap-tools, there is no direct attribute for first_name and last_name in the msg object
                    # last_name=last_name,
                    from_email=msg.from_,
                    subject=msg.subject,
                    body=msg.text or msg.html
                )

    # After fetching, redirect to the inbox page
    return render(request, 'inbox.html')


@login_required
def inbox_view(request):
    # This view simply displays the emails that have been saved to the database
    # It does not connect to the IMAP server.
    emails = Message.objects.all().order_by('-received_at')
    context = {
        'emails': emails
    }
    return render(request, 'inbox.html', context)