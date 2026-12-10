# outpatient_system/utils.py

def user_is_admin(user):
    return user.groups.filter(name='Admin').exists()

def user_is_staff(user):
    return user.groups.filter(name='Staff').exists() or user_is_admin(user)