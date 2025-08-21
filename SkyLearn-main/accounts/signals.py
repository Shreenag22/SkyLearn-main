from .utils import (
    generate_student_credentials,
    generate_lecturer_credentials,
    send_new_account_email,
)



def post_save_account_receiver(instance=None, created=False, *args, **kwargs):
    """
    Send email notification
    """
    if created:
        # Only generate credentials if username is empty (self-signup sets username)
        if not instance.username:
            if instance.is_student:
                username, password = generate_student_credentials()
                instance.username = username
                instance.set_password(password)
                instance.save()
                send_new_account_email(instance, password)

            elif instance.is_lecturer:
                username, password = generate_lecturer_credentials()
                instance.username = username
                instance.set_password(password)
                instance.save()
                send_new_account_email(instance, password)
