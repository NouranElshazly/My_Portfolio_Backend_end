from rest_framework import generics, status
from rest_framework.response import Response
from django.core.mail import send_mail
from django.conf import settings
from .models import ContactMessage
from .serializers import ContactMessageSerializer


def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        return x_forwarded_for.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR')


class ContactMessageCreateView(generics.CreateAPIView):
    """
    POST /api/contact/
    Saves the message to the database and sends notification emails.
    """
    serializer_class = ContactMessageSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # Save to DB with IP
        contact = serializer.save(ip_address=get_client_ip(request))

        # ── Email to portfolio owner ──────────────────────────────────────────
        owner_subject = f"[Portfolio] New message from {contact.name}: {contact.subject}"
        owner_body = (
            f"You received a new contact form submission.\n\n"
            f"Name   : {contact.name}\n"
            f"Email  : {contact.email}\n"
            f"Subject: {contact.subject}\n\n"
            f"Message:\n{contact.message}\n\n"
            f"---\nReply directly to {contact.email}"
        )

        # ── Auto-reply to sender ──────────────────────────────────────────────
        reply_subject = f"Thanks for reaching out, {contact.name}!"
        reply_body = (
            f"Hi {contact.name},\n\n"
            f"Thank you for your message! I've received your inquiry about '{contact.subject}' "
            f"and will get back to you as soon as possible, usually within 24-48 hours.\n\n"
            f"Best regards,\nYour Portfolio\n\n"
            f"---\nThis is an automated reply. Please do not reply to this email."
        )

        try:
            # Notify owner
            send_mail(
                subject=owner_subject,
                message=owner_body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.CONTACT_RECIPIENT_EMAIL],
                fail_silently=False,
            )
            # Auto-reply to sender
            send_mail(
                subject=reply_subject,
                message=reply_body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[contact.email],
                fail_silently=True,  # Don't fail if auto-reply fails
            )
            email_sent = True
        except Exception as e:
            email_sent = False
            print(f"Email error: {e}")

        headers = self.get_success_headers(serializer.data)
        return Response(
            {
                "success": True,
                "message": "Your message has been sent successfully! I'll get back to you soon.",
                "email_sent": email_sent,
                "data": serializer.data,
            },
            status=status.HTTP_201_CREATED,
            headers=headers,
        )
