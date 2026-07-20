"""
Utility functions for IT Staff.
"""
def is_it_staff(user):

    return (
        user.is_authenticated and
        user.department and
        user.department.name.strip().lower() == "it department"
    )