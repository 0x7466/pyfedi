from flask import Blueprint
from flask_smorest import Blueprint as ApiBlueprint


# Non-documented routes in swagger UI
bp = Blueprint('api_alpha', __name__)

# Different blueprints to organize different api namespaces
site_bp = ApiBlueprint(
    "Site",
    __name__,
    url_prefix="/api/alpha",
    description="",
)

misc_bp = ApiBlueprint(
    "Miscellaneous",
    __name__,
    url_prefix="/api/alpha",
    description="",
)

community_bp = ApiBlueprint(
    "Community",
    __name__,
    url_prefix="/api/alpha",
    description="",
)

post_bp = ApiBlueprint(
    "Post",
    __name__,
    url_prefix="/api/alpha",
    description="",
)

comment_bp = ApiBlueprint(
    "Comment", 
    __name__,
    url_prefix="/api/alpha",
    description="",
)

user_bp = ApiBlueprint(
    "User",
    __name__,
    url_prefix="/api/alpha", 
    description="",
)

private_message_bp = ApiBlueprint(
    "Private Message",
    __name__,
    url_prefix="/api/alpha",
    description="",
)

upload_bp = ApiBlueprint(
    "Upload",
    __name__,
    url_prefix="/api/alpha",
    description="",
)

moderation_bp = ApiBlueprint(
    "Moderation",
    __name__,
    url_prefix="/api/alpha",
    description="",
)

from app.api.alpha import routes
