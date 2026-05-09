import structlog

from app.core.config import settings

logger = structlog.get_logger(
    wrapper_class=structlog.make_filtering_bound_logger(settings.log_level)
)
