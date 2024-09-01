from fastapi import status


class Aci-pilotException(Exception):  # noqa: N818
    """
    Base class for all Aci-pilot exceptions with consistent structure.

    Attributes:
        title (str): error title.
        message (str): an optional detailed error message.
        error_code (int): HTTP status code to identify the error type.
    """

    def __init__(
        self,
        title: str,
        message: str | None = None,
        error_code: int = status.HTTP_400_BAD_REQUEST,
    ):
        super().__init__(title, message, error_code)
        self.title = title
        self.message = message
        self.error_code = error_code

    def __str__(self) -> str:
        """
        String representation that combines title and message (if available)
        """
        if self.message:
            return f"{self.title}: {self.message}"
        return self.title


class UnexpectedError(Aci-pilotException):
    """
    Exception raised when an unexpected error occurs
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Unexpected error",
            message=message,
            error_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )


class AuthenticationError(Aci-pilotException):
    """
    Exception raised when an authentication error occurs
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Authentication error",
            message=message,
            error_code=status.HTTP_401_UNAUTHORIZED,
        )


class NoImplementationFound(Aci-pilotException):
    """
    Exception raised when a feature or function is not implemented
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="No implementation found",
            message=message,
            error_code=status.HTTP_501_NOT_IMPLEMENTED,
        )


class ProjectNotFound(Aci-pilotException):
    """
    Exception raised when a project is not found
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Project not found",
            message=message,
            error_code=status.HTTP_404_NOT_FOUND,
        )


class ProjectAccessDenied(Aci-pilotException):
    """
    Exception raised when a project is not accessible to a user
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Project access denied",
            message=message,
            error_code=status.HTTP_403_FORBIDDEN,
        )


class OrgAccessDenied(Aci-pilotException):
    """
    Exception raised when an organization is not accessible to a user
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Org access denied",
            message=message,
            error_code=status.HTTP_403_FORBIDDEN,
        )


class AppNotFound(Aci-pilotException):
    """
    Exception raised when an app is not found
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="App not found", message=message, error_code=status.HTTP_404_NOT_FOUND
        )


class AppConfigurationNotFound(Aci-pilotException):
    """
    Exception raised when an app configuration is not found
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="App configuration not found",
            message=message,
            error_code=status.HTTP_404_NOT_FOUND,
        )


class AppConfigurationDisabled(Aci-pilotException):
    """
    Exception raised when an app configuration is disabled
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="App configuration disabled",
            message=message,
            error_code=status.HTTP_403_FORBIDDEN,
        )


class AppConfigurationAlreadyExists(Aci-pilotException):
    """
    Exception raised when an app configuration already exists
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="App configuration already exists",
            message=message,
            error_code=status.HTTP_409_CONFLICT,
        )


class AppSecuritySchemeNotSupported(Aci-pilotException):
    """
    Exception raised when a security scheme is not supported by an app
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Specified security scheme not supported by the app",
            message=message,
            error_code=status.HTTP_400_BAD_REQUEST,
        )


class InvalidBearerToken(Aci-pilotException):
    """
    Exception raised when a http bearer token is invalid
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Invalid bearer token",
            message=message,
            error_code=status.HTTP_401_UNAUTHORIZED,
        )


class InvalidAPIKey(Aci-pilotException):
    """
    Exception raised when an API key is invalid
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Invalid API key",
            message=message,
            error_code=status.HTTP_401_UNAUTHORIZED,
        )


class DailyQuotaExceeded(Aci-pilotException):
    """
    Exception raised when a daily quota is exceeded
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Daily quota exceeded",
            message=message,
            error_code=status.HTTP_401_UNAUTHORIZED,
        )


class MonthlyQuotaExceeded(Aci-pilotException):
    """
    Exception raised when a monthly quota is exceeded
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Monthly quota exceeded",
            message=message,
            error_code=status.HTTP_429_TOO_MANY_REQUESTS,
        )


class MaxProjectsReached(Aci-pilotException):
    """
    Exception raised when a user/organization has reached the maximum number of projects
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Max projects reached",
            message=message,
            error_code=status.HTTP_403_FORBIDDEN,
        )


class MaxAgentsReached(Aci-pilotException):
    """
    Exception raised when a project has reached the maximum number of agents
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Max agents reached",
            message=message,
            error_code=status.HTTP_403_FORBIDDEN,
        )


class UserNotFound(Aci-pilotException):
    """
    Exception raised when a user is not found
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="User not found",
            message=message,
            error_code=status.HTTP_404_NOT_FOUND,
        )


class FunctionNotFound(Aci-pilotException):
    """
    Exception raised when a function is not found
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Function not found",
            message=message,
            error_code=status.HTTP_404_NOT_FOUND,
        )


class InvalidFunctionInput(Aci-pilotException):
    """
    Exception raised when a function input is invalid
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Invalid function input",
            message=message,
            error_code=status.HTTP_400_BAD_REQUEST,
        )


class InvalidFunctionDefinitionFormat(Aci-pilotException):
    """
    Exception raised when an invalid function definition format is provided
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Invalid function definition format",
            message=message,
            error_code=status.HTTP_400_BAD_REQUEST,
        )


class LinkedAccountAlreadyExists(Aci-pilotException):
    """
    Exception raised when a linked account already exists
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Linked account already exists",
            message=message,
            error_code=status.HTTP_409_CONFLICT,
        )


class LinkedAccountNotFound(Aci-pilotException):
    """
    Exception raised when a linked account is not found
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Linked account not found", message=message, error_code=status.HTTP_404_NOT_FOUND
        )


class LinkedAccountDisabled(Aci-pilotException):
    """
    Exception raised when a linked account is disabled
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Linked account disabled",
            message=message,
            error_code=status.HTTP_403_FORBIDDEN,
        )


class AgentNotFound(Aci-pilotException):
    """
    Exception raised when an agent is not found
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Agent not found",
            message=message,
            error_code=status.HTTP_404_NOT_FOUND,
        )


class AppNotAllowedForThisAgent(Aci-pilotException):
    """
    Exception raised when an app is not allowed to be used by an agent
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="App not allowed for this agent",
            message=message,
            error_code=status.HTTP_401_UNAUTHORIZED,
        )


class FunctionNotEnabledInAppConfiguration(Aci-pilotException):
    """
    Exception raised when a function is not enabled for an agent
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Function not enabled in this app configuration",
            message=message,
            error_code=status.HTTP_403_FORBIDDEN,
        )


class CustomInstructionViolation(Aci-pilotException):
    """
    Exception raised when a function execution is reject due to a custom instruction
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Custom instruction violation",
            message=message,
            error_code=status.HTTP_403_FORBIDDEN,
        )


class AgentSecretsManagerError(Aci-pilotException):
    """
    Exception raised when an error occurs in the Agent Secrets Manager
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Agent Secrets Manager error",
            message=message,
            error_code=status.HTTP_400_BAD_REQUEST,
        )


class DependencyCheckError(Aci-pilotException):
    """
    Exception raised when a dependency check fails
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Dependency check error",
            message=message,
            error_code=status.HTTP_400_BAD_REQUEST,
        )


class SubscriptionPlanNotFound(Aci-pilotException):
    """
    Exception raised when a plan is not found
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Subscription plan not found",
            message=message,
            error_code=status.HTTP_404_NOT_FOUND,
        )


class BillingError(Aci-pilotException):
    """
    Exception raised when a billing error occurs
    """

    def __init__(
        self,
        message: str | None = None,
        error_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
    ):
        super().__init__(
            title="Billing error",
            message=message,
            error_code=error_code,
        )


class OAuth2Error(Aci-pilotException):
    """
    Exception raised when an OAuth2 error occurs
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="OAuth2 error",
            message=message,
            error_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )


class MaxUniqueLinkedAccountOwnerIdsReached(Aci-pilotException):
    """Raised when an organization has reached its maximum allowed linked accounts for an app."""

    def __init__(self, plan: str | None = None, message: str | None = None):
        title = "Max unique linked account owner ids reached"
        if plan:
            title = f"{title} for the {plan} plan"
        super().__init__(
            title=title,
            message=message,
            error_code=status.HTTP_403_FORBIDDEN,
        )


class ProjectCreationError(Aci-pilotException):
    """
    Exception raised when there is an error creating a project
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Failed to create project",
            message=message,
            error_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )


class ProjectIsLastInOrgError(Aci-pilotException):
    """
    Exception raised when a project cannot be deleted
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Project is the last in the organization",
            message=message,
            error_code=status.HTTP_409_CONFLICT,
        )


class MaxAgentSecretsReached(Aci-pilotException):
    """
    Exception raised when a project has reached the maximum number of agent secrets allowed by their subscription plan
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Max agent secrets reached",
            message=message,
            error_code=status.HTTP_403_FORBIDDEN,
        )


class FrontendQaAgentError(Aci-pilotException):
    """
    Exception raised when an error occurs in the Frontend QA Agent
    """

    def __init__(self, message: str | None = None):
        super().__init__(
            title="Frontend QA Agent error",
            message=message,
            error_code=status.HTTP_400_BAD_REQUEST,
        )
