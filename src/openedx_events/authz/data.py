"""Data attributes for events related to the authorization framework."""

import attr


@attr.s(frozen=True)
class RoleAssignmentData:
    """
    Data related to a specific role assignment.

    A role assignment represents the assignment of a role to a subject (e.g., user)
    within a specific scope (e.g., course, organization).

    Attributes:
        operation (str): The operation being performed (e.g., 'created', 'deleted').
        subject (str): The subject to which the role is assigned (e.g., 'user^john_doe').
        role (str): The role that is assigned (e.g., 'role^course_admin').
        scope (str): The scope in which the role is assigned (e.g., 'course-v1^course-v1:edX+DemoX+Demo_Course').
        actor_id (int): The database ID of the actor performing the operation, if available.
        role_change_id (str): The ``change_id`` of the role definition change that caused this
            assignment change (e.g., the removal of a custom role), if any. Direct assignments
            and removals leave it as ``None``.
    """

    operation = attr.ib(type=str)
    subject = attr.ib(type=str)
    role = attr.ib(type=str)
    scope = attr.ib(type=str)
    actor_id = attr.ib(type=int, default=None)
    role_change_id = attr.ib(type=str, default=None)


@attr.s(frozen=True)
class RoleDefinitionData:
    """
    Data related to a change to a custom role definition.

    A role definition is the set of permissions a role grants and its display fields. The event
    type tells whether the custom role was created, updated or deleted. Static roles, defined in
    schema files, send no role definition events.

    Attributes:
        change_id (str): A UUID that identifies this change. Assignment changes caused by it carry
            the same value in ``RoleAssignmentData.role_change_id``.
        role (str): The namespaced key of the role (e.g., 'role^custom_course_designer').
        changes (str): A JSON object, as a string, describing the change: the full role for a
            creation or deletion, or only the fields that changed for an update.
        actor_id (int): The database ID of the actor performing the operation, if available.
    """

    change_id = attr.ib(type=str)
    role = attr.ib(type=str)
    changes = attr.ib(type=str)
    actor_id = attr.ib(type=int, default=None)
