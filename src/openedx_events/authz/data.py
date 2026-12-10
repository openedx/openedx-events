"""Data attributes for events related to the authorization framework."""

from typing import List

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
    Data related to a custom role definition that was created or removed.

    A role definition is the set of permissions a role grants and its display fields. The event
    type tells whether the custom role was created or removed, and the fields hold the full role:
    as created, or as it was just before its removal. Static roles, defined in schema files, send
    no role definition events.

    Attributes:
        change_id (str): A UUID that identifies this change. Assignment changes caused by it carry
            the same value in ``RoleAssignmentData.role_change_id``.
        role (str): The namespaced key of the role (e.g., 'role^custom_course_designer').
        display_name (str): The name shown to administrators (e.g., 'Course Designer').
        description (str): The description of the role, which may be empty.
        scope_types (List[str]): The resource types the role applies to (e.g., ['course-v1']).
        permissions (List[str]): The sorted IDs of every permission the role grants
            (e.g., ['courses.view_course']).
        actor_id (int): The database ID of the actor performing the operation, if available.
    """

    change_id = attr.ib(type=str)
    role = attr.ib(type=str)
    display_name = attr.ib(type=str)
    description = attr.ib(type=str)
    scope_types = attr.ib(type=List[str], factory=list)
    permissions = attr.ib(type=List[str], factory=list)
    actor_id = attr.ib(type=int, default=None)


@attr.s(frozen=True)
class RoleDescriptionChangeData:
    """
    Data related to a change to the description of a custom role.

    Attributes:
        old (str): The description before the change, which may be empty.
        new (str): The description after the change, which may be empty.
    """

    old = attr.ib(type=str)
    new = attr.ib(type=str)


@attr.s(frozen=True)
class RoleDefinitionChangeData:
    """
    Data related to a change to the description or permissions of a custom role.

    Only the parts that changed are set: ``description`` is ``None`` and the permission lists are
    empty when they did not change. A deployment that drops the grants of removed permissions
    sends one change per affected role, with only ``permissions_removed`` set and no actor.

    Attributes:
        change_id (str): A UUID that identifies this change.
        role (str): The namespaced key of the role (e.g., 'role^custom_course_designer').
        description (RoleDescriptionChangeData): The old and new description, or ``None`` if the
            description did not change.
        permissions_added (List[str]): The sorted IDs of the permissions the role now grants.
        permissions_removed (List[str]): The sorted IDs of the permissions the role no longer grants.
        actor_id (int): The database ID of the actor performing the operation, if available.
    """

    change_id = attr.ib(type=str)
    role = attr.ib(type=str)
    description = attr.ib(type=RoleDescriptionChangeData, default=None)
    permissions_added = attr.ib(type=List[str], factory=list)
    permissions_removed = attr.ib(type=List[str], factory=list)
    actor_id = attr.ib(type=int, default=None)
