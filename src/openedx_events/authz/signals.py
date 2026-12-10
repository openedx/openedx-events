"""
Standard Open edX events related to the Open edX authorization framework.

This module defines signals that are used to notify other parts of the system
about changes or actions related to authorization.
"""

from openedx_events.authz.data import RoleAssignmentData, RoleDefinitionChangeData, RoleDefinitionData
from openedx_events.tooling import OpenEdxPublicSignal

# .. event_type: org.openedx.authz.role_assignment.created
# .. event_name: ROLE_ASSIGNMENT_CREATED
# .. event_key_field: user.pii.username
# .. event_description: Emitted when a role assignment is created in Open edX.
# .. event_data: RoleAssignmentData
# .. event_trigger_repository: openedx/openedx-authz
ROLE_ASSIGNMENT_CREATED = OpenEdxPublicSignal(
    event_type="org.openedx.authz.role_assignment.created",
    data={
        "role_assignment": RoleAssignmentData,
    }
)


# .. event_type: org.openedx.authz.role_assignment.deleted
# .. event_name: ROLE_ASSIGNMENT_DELETED
# .. event_key_field: user.pii.username
# .. event_description: Emitted when a role assignment is deleted in Open edX.
# .. event_data: RoleAssignmentData
# .. event_trigger_repository: openedx/openedx-authz
ROLE_ASSIGNMENT_DELETED = OpenEdxPublicSignal(
    event_type="org.openedx.authz.role_assignment.deleted",
    data={
        "role_assignment": RoleAssignmentData,
    }
)


# .. event_type: org.openedx.authz.role_definition.created
# .. event_name: ROLE_DEFINITION_CREATED
# .. event_key_field: role_definition.role
# .. event_description: Emitted when a custom role is created in Open edX.
# .. event_data: RoleDefinitionData
# .. event_trigger_repository: openedx/openedx-authz
ROLE_DEFINITION_CREATED = OpenEdxPublicSignal(
    event_type="org.openedx.authz.role_definition.created",
    data={
        "role_definition": RoleDefinitionData,
    }
)


# .. event_type: org.openedx.authz.role_definition.updated
# .. event_name: ROLE_DEFINITION_UPDATED
# .. event_key_field: role_definition.role
# .. event_description: Emitted when a custom role's description or permissions change in Open edX.
# .. event_data: RoleDefinitionChangeData
# .. event_trigger_repository: openedx/openedx-authz
ROLE_DEFINITION_UPDATED = OpenEdxPublicSignal(
    event_type="org.openedx.authz.role_definition.updated",
    data={
        "role_definition": RoleDefinitionChangeData,
    }
)


# .. event_type: org.openedx.authz.role_definition.deleted
# .. event_name: ROLE_DEFINITION_DELETED
# .. event_key_field: role_definition.role
# .. event_description: Emitted when a custom role is removed in Open edX.
# .. event_data: RoleDefinitionData
# .. event_trigger_repository: openedx/openedx-authz
ROLE_DEFINITION_DELETED = OpenEdxPublicSignal(
    event_type="org.openedx.authz.role_definition.deleted",
    data={
        "role_definition": RoleDefinitionData,
    }
)
