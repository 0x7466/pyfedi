from enum import Enum
from marshmallow import Schema, fields, EXCLUDE


# Custom enum class where str() returns the value
class StrEnum(Enum):
    def __str__(self):
        return self.value


# Enums used in other schema
class RegistrationEnum(StrEnum):
    CLOSED = "Closed"
    REQUIRE_APPLICATION = "RequireApplication"
    OPEN = "Open"


class SearchTypeEnum(StrEnum):
    COMMUNITIES = "Communities"
    POSTS = "Posts"
    USERS = "Users"
    URL = "Url"


class SortEnum(StrEnum):
    ACTIVE = "Active"
    HOT = "Hot"
    NEW = "New"
    TOP_HOUR = "TopHour"
    TOP_SIX_HOUR = "TopSixHour"
    TOP_TWELVE_HOUR = "TopTwelveHour"
    TOP_DAY = "TopDay"
    TOP_WEEK = "TopWeek"
    TOP_MONTH = "TopMonth"
    TOP_THREE_MONTHS = "TopThreeMonths"
    TOP_SIX_MONTHS = "TopSixMonths"
    TOP_NINE_MONTHS = "TopNineMonths"
    TOP_YEAR = "TopYear"
    TOP_ALL = "TopAll"
    SCALED = "Scaled"


class CommentSortEnum(StrEnum):
    HOT = "Hot"
    TOP = "Top"
    NEW = "New"
    OLD = "Old"


class ListingTypeEnum(StrEnum):
    ALL = "All"
    LOCAL = "Local"
    SUBSCRIBED = "Subscribed"
    POPULAR = "Popular"
    MODERATING = "Moderating"
    MODERATOR_VIEW = "ModeratorView"


class SubscribedTypeEnum(StrEnum):
    SUBSCRIBED = "Subscribed"
    NOT_SUBSCRIBED = "NotSubscribed"
    PENDING = "Pending"


class DefaultError(Schema):
    message = fields.String()

class Person(Schema):
    class Meta:
        unknown = EXCLUDE
    
    about = fields.String()
    actor_id = fields.Url(required=True)
    avatar = fields.Url()
    banned = fields.Boolean(required=True)
    banner = fields.Url()
    bot = fields.Boolean(required=True)
    deleted = fields.Boolean(required=True)
    flair = fields.String()
    id = fields.Integer(required=True)
    instance_id = fields.Integer(required=True)
    local = fields.Boolean(required=True)
    published = fields.String()
    title = fields.String()
    user_name = fields.String(required=True)


class PersonAggregates(Schema):
    comment_count = fields.Integer(required=True)
    person_id = fields.Integer(required=True)
    post_count = fields.Integer(required=True)


class PersonView(Schema):
    class Meta:
        unknown = EXCLUDE
    
    activity_alert = fields.Boolean(required=True)
    counts = fields.Nested(PersonAggregates, required=True)
    is_admin = fields.Boolean(required=True)
    person = fields.Nested(Person, required=True)


class LanguageView(Schema):
    class Meta:
        unknown = EXCLUDE
    
    code = fields.String()
    id = fields.Integer()
    name = fields.String()


class Site(Schema):
    class Meta:
        unknown = EXCLUDE
    
    actor_id = fields.Url(required=True)
    all_languages = fields.List(fields.Nested(LanguageView))
    description = fields.String()
    enable_downvotes = fields.Boolean()
    icon = fields.Url()
    name = fields.String(required=True)
    registration_mode = fields.Enum(RegistrationEnum, by_value=True)
    sidebar = fields.String()
    user_count = fields.Integer()


class Community(Schema):
    class Meta:
        unknown = EXCLUDE
    
    actor_id = fields.Url(required=True)
    ap_domain = fields.String()
    banned = fields.Boolean()
    banner = fields.Url()
    deleted = fields.Boolean(required=True)
    description = fields.String()
    hidden = fields.Boolean(required=True)
    icon = fields.Url()
    id = fields.Integer(required=True)
    instance_id = fields.Integer(required=True)
    local = fields.Boolean(required=True)
    name = fields.String(required=True)
    nsfw = fields.Boolean(required=True)
    posting_warning = fields.String()
    published = fields.String(required=True)
    removed = fields.Boolean(required=True)
    restricted_to_mods = fields.Boolean(required=True)
    title = fields.String(required=True)
    updated = fields.String()


class CommunityBlockView(Schema):
    class Meta:
        unknown = EXCLUDE
    
    community = fields.Nested(Community)
    person = fields.Nested(Person)


class CommunityFollowerView(Schema):
    class Meta:
        unknown = EXCLUDE
    
    community = fields.Nested(Community, required=True)
    follower = fields.Nested(Person, required=True)


class Instance(Schema):
    class Meta:
        unknown = EXCLUDE
    
    domain = fields.String(required=True)
    id = fields.Integer(required=True)
    published = fields.String(required=True)
    software = fields.String()
    updated = fields.String()
    version = fields.String()


class InstanceBlockView(Schema):
    class Meta:
        unknown = EXCLUDE
    
    instance = fields.Nested(Instance, required=True)
    person = fields.Nested(Person, required=True)
    site = fields.Nested(Site, required=True)


class LocalUser(Schema):
    default_comment_sort_type = fields.Enum(CommentSortEnum, by_value=True, required=True)
    default_listing_type = fields.Enum(ListingTypeEnum, by_value=True, required=True)
    default_sort_type = fields.Enum(SortEnum, by_value=True, required=True)
    show_bot_accounts = fields.Boolean(required=True)
    show_nsfw = fields.Boolean(required=True)
    show_read_posts = fields.Boolean(required=True)
    show_scores = fields.Boolean(required=True)


class LocalUserView(Schema):
    class Meta:
        unknown = EXCLUDE
    
    counts = fields.Nested(PersonAggregates, required=True)
    local_user = fields.Nested(LocalUser, required=True)
    person = fields.Nested(Person, required=True)


class CommunityModeratorView(Schema):
    class Meta:
        unknown = EXCLUDE
    
    community = fields.Nested(Community, required=True)
    moderator = fields.Nested(Person, required=True)


class PersonBlockView(Schema):
    class Meta:
        unknown = EXCLUDE
    
    person = fields.Nested(Person, required=True)
    target = fields.Nested(Person, required=True)


class MyUserInfo(Schema):
    class Meta:
        unknown = EXCLUDE
    
    community_blocks = fields.List(fields.Nested(CommunityBlockView), required=True)
    discussion_languages = fields.List(fields.Nested(LanguageView), required=True)
    follows = fields.List(fields.Nested(CommunityFollowerView), required=True)
    instance_blocks = fields.List(fields.Nested(InstanceBlockView), required=True)
    local_user_view = fields.Nested(LocalUserView, required=True)
    moderates = fields.List(fields.Nested(CommunityModeratorView), required=True)
    person_blocks = fields.List(fields.Nested(PersonBlockView), required=True)


class Post(Schema):
    class Meta:
        unknown = EXCLUDE
    
    id = fields.Integer(required=True)
    title = fields.String(required=True)
    url = fields.Url()
    body = fields.String()
    user_id = fields.Integer(required=True)
    community_id = fields.Integer(required=True)
    removed = fields.Boolean(required=True)
    locked = fields.Boolean(required=True)
    published = fields.String(required=True)
    updated = fields.String()
    deleted = fields.Boolean(required=True)
    nsfw = fields.Boolean(required=True)
    thumbnail_url = fields.Url()
    small_thumbnail_url = fields.Url()
    ap_id = fields.Url(required=True)
    local = fields.Boolean(required=True)
    language_id = fields.Integer(required=True)
    sticky = fields.Boolean(required=True)
    alt_text = fields.String()


class Comment(Schema):
    class Meta:
        unknown = EXCLUDE
    
    id = fields.Integer(required=True)
    user_id = fields.Integer(required=True)
    post_id = fields.Integer(required=True)
    body = fields.String(required=True)
    removed = fields.Boolean(required=True)
    published = fields.String(required=True)
    updated = fields.String()
    edited_at = fields.String()
    deleted = fields.Boolean(required=True)
    ap_id = fields.Url(required=True)
    local = fields.Boolean(required=True)
    path = fields.String(required=True)
    distinguished = fields.Boolean()
    language_id = fields.Integer(required=True)
    repliesEnabled = fields.Boolean()


class PostAggregates(Schema):
    class Meta:
        unknown = EXCLUDE
    
    post_id = fields.Integer(required=True)
    comments = fields.Integer(required=True)
    score = fields.Integer(required=True)
    upvotes = fields.Integer(required=True)
    downvotes = fields.Integer(required=True)
    published = fields.String(required=True)
    newest_comment_time = fields.String(required=True)


class CommentAggregates(Schema):
    class Meta:
        unknown = EXCLUDE
    
    comment_id = fields.Integer(required=True)
    score = fields.Integer(required=True)
    upvotes = fields.Integer(required=True)
    downvotes = fields.Integer(required=True)
    published = fields.String(required=True)
    child_count = fields.Integer(required=True)


class CommunityAggregates(Schema):
    class Meta:
        unknown = EXCLUDE
    
    id = fields.Integer(required=True)
    subscriptions_count = fields.Integer(required=True)
    total_subscriptions_count = fields.Integer(required=True)
    post_count = fields.Integer(required=True)
    post_reply_count = fields.Integer(required=True)
    published = fields.String(required=True)
    active_daily = fields.Integer()
    active_weekly = fields.Integer()
    active_monthly = fields.Integer()
    active_6monthly = fields.Integer()


class PostView(Schema):
    class Meta:
        unknown = EXCLUDE
    
    post = fields.Nested(Post, required=True)
    creator = fields.Nested(Person, required=True)
    community = fields.Nested(Community, required=True)
    creator_banned_from_community = fields.Boolean(required=True)
    banned_from_community = fields.Boolean(required=True)
    creator_is_moderator = fields.Boolean(required=True)
    creator_is_admin = fields.Boolean(required=True)
    counts = fields.Nested(PostAggregates, required=True)
    subscribed = fields.String(required=True)
    saved = fields.Boolean(required=True)
    activity_alert = fields.Boolean(required=True)
    read = fields.Boolean(required=True)
    hidden = fields.Boolean(required=True)
    my_vote = fields.Integer()
    unread_comments = fields.Integer(required=True)
    filtered = fields.Boolean()
    blurred = fields.Boolean()


class CommentView(Schema):
    class Meta:
        unknown = EXCLUDE
    
    comment = fields.Nested(Comment, required=True)
    creator = fields.Nested(Person, required=True)
    post = fields.Nested(Post, required=True)
    community = fields.Nested(Community, required=True)
    counts = fields.Nested(CommentAggregates, required=True)
    creator_banned_from_community = fields.Boolean(required=True)
    banned_from_community = fields.Boolean(required=True)
    creator_is_moderator = fields.Boolean(required=True)  
    creator_is_admin = fields.Boolean(required=True)
    subscribed = fields.String(required=True)
    saved = fields.Boolean(required=True)
    activity_alert = fields.Boolean(required=True)
    creator_blocked = fields.Boolean(required=True)
    my_vote = fields.Integer()
    canAuthUserModerate = fields.Boolean()


class CommunityView(Schema):
    class Meta:
        unknown = EXCLUDE
    
    community = fields.Nested(Community, required=True)
    subscribed = fields.String(required=True)
    blocked = fields.Boolean(required=True)
    counts = fields.Nested(CommunityAggregates, required=True)
    activity_alert = fields.Boolean(required=True)


class GetSiteResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    admins = fields.List(fields.Nested(PersonView), required=True)
    my_user = fields.Nested(MyUserInfo)
    site = fields.Nested(Site, required=True)
    version = fields.String(required=True, metadata={"title": "Software version"})


# Request schemas for endpoints
class BlockInstanceRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    instance_id = fields.Integer(required=True)
    block = fields.Boolean(required=True)


class SearchRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    q = fields.String()
    type_ = fields.Enum(SearchTypeEnum, by_value=True)
    sort = fields.Enum(SortEnum, by_value=True)
    listing_type = fields.Enum(ListingTypeEnum, by_value=True)
    page = fields.Integer()
    limit = fields.Integer()


class ResolveObjectRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    q = fields.String(required=True)


# Response schemas for endpoints
class BlockInstanceResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    blocked = fields.Boolean(required=True)


class SearchResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    type_ = fields.String(required=True)
    posts = fields.List(fields.Nested(PostView), required=True)
    communities = fields.List(fields.Nested(CommunityView), required=True)
    users = fields.List(fields.Nested(PersonView), required=True)
    comments = fields.List(fields.Nested(CommentView), required=True)


class ResolveObjectResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    comment = fields.Nested(CommentView)
    post = fields.Nested(PostView)
    community = fields.Nested(CommunityView)
    person = fields.Nested(PersonView)


class InstanceWithoutFederationState(Schema):
    class Meta:
        unknown = EXCLUDE
    
    id = fields.Integer(required=True)
    domain = fields.String(required=True)
    published = fields.String(required=True)
    updated = fields.String(required=True)
    software = fields.String()
    version = fields.String()


class FederatedInstancesView(Schema):
    class Meta:
        unknown = EXCLUDE
    
    linked = fields.List(fields.Nested(InstanceWithoutFederationState), required=True)
    allowed = fields.List(fields.Nested(InstanceWithoutFederationState), required=True)
    blocked = fields.List(fields.Nested(InstanceWithoutFederationState), required=True)


class GetFederatedInstancesResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    federated_instances = fields.Nested(FederatedInstancesView, required=True)


# Community request schemas
class GetCommunityRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    id = fields.Integer()
    name = fields.String()


class ListCommunitiesRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    type_ = fields.Enum(ListingTypeEnum, by_value=True)
    sort = fields.Enum(SortEnum, by_value=True)
    show_nsfw = fields.Boolean()
    page = fields.Integer()
    limit = fields.Integer()
    q = fields.String()


class FollowCommunityRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    community_id = fields.Integer(required=True)
    follow = fields.Boolean(required=True)


class BlockCommunityRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    community_id = fields.Integer(required=True)
    block = fields.Boolean(required=True)


class SubscribeCommunityRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    community_id = fields.Integer(required=True)
    subscribe = fields.Boolean(required=True)


# Community response schemas
class GetCommunityResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    community_view = fields.Nested(CommunityView, required=True)
    moderators = fields.List(fields.Nested(CommunityModeratorView), required=True)
    discussion_languages = fields.List(fields.Integer(), required=True)


class ListCommunitiesResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    communities = fields.List(fields.Nested(CommunityView), required=True)
    next_page = fields.String()


class CommunityResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    community_view = fields.Nested(CommunityView, required=True)
    discussion_languages = fields.List(fields.Integer(), required=True)


class BlockCommunityResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    community_view = fields.Nested(CommunityView, required=True)
    blocked = fields.Boolean(required=True)


class AddModeratorResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    moderators = fields.List(fields.Nested(CommunityModeratorView), required=True)


# Additional community request schemas
class CreateCommunityRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    name = fields.String(required=True)
    title = fields.String(required=True)
    description = fields.String()
    rules = fields.String()
    icon_url = fields.Url()
    banner_url = fields.Url()
    nsfw = fields.Boolean()
    restricted_to_mods = fields.Boolean()
    local_only = fields.Boolean()
    discussion_languages = fields.List(fields.Integer())


class EditCommunityRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    community_id = fields.Integer(required=True)
    title = fields.String()
    description = fields.String()
    rules = fields.String()
    icon_url = fields.Url()
    banner_url = fields.Url()
    nsfw = fields.Boolean()
    restricted_to_mods = fields.Boolean()
    local_only = fields.Boolean()
    discussion_languages = fields.List(fields.Integer())


class DeleteCommunityRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    community_id = fields.Integer(required=True)
    deleted = fields.Boolean(required=True)


class AddModeratorRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    community_id = fields.Integer(required=True)
    person_id = fields.Integer(required=True)
    added = fields.Boolean(required=True)


# Post request schemas
class CreatePostRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    title = fields.String(required=True)
    community_id = fields.Integer(required=True)
    url = fields.Url()
    body = fields.String()
    nsfw = fields.Boolean()
    language_id = fields.Integer()


class EditPostRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    post_id = fields.Integer(required=True)
    title = fields.String()
    url = fields.Url()
    body = fields.String()
    nsfw = fields.Boolean()
    language_id = fields.Integer()


class GetPostRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    id = fields.Integer()
    comment_id = fields.Integer()


class ListPostsRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    type_ = fields.Enum(ListingTypeEnum, by_value=True)
    sort = fields.Enum(SortEnum, by_value=True)
    page = fields.Integer()
    page_cursor = fields.Integer()
    limit = fields.Integer()
    community_id = fields.Integer()
    community_name = fields.String()
    person_id = fields.Integer()
    liked_only = fields.Boolean()
    saved_only = fields.Boolean()
    q = fields.String()


class LikePostRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    post_id = fields.Integer(required=True)
    score = fields.Integer(required=True)
    private = fields.Boolean()


class SavePostRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    post_id = fields.Integer(required=True)
    save = fields.Boolean(required=True)


class DeletePostRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    post_id = fields.Integer(required=True)
    deleted = fields.Boolean(required=True)


class ReportPostRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    post_id = fields.Integer(required=True)
    reason = fields.String(required=True)


class LockPostRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    post_id = fields.Integer(required=True)
    locked = fields.Boolean(required=True)


class FeaturePostRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    post_id = fields.Integer(required=True)
    featured = fields.Boolean(required=True)
    feature_type = fields.String(required=True)


class RemovePostRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    post_id = fields.Integer(required=True)
    removed = fields.Boolean(required=True)
    reason = fields.String()


class MarkPostAsReadRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    post_id = fields.Integer()
    post_ids = fields.List(fields.Integer())
    read = fields.Boolean(required=True)


class SubscribePostRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    post_id = fields.Integer(required=True)
    subscribe = fields.Boolean(required=True)


# Comment request schemas
class CreateCommentRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    body = fields.String(required=True)
    post_id = fields.Integer(required=True)
    parent_id = fields.Integer(allow_none=True)
    language_id = fields.Integer()


class EditCommentRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    comment_id = fields.Integer(required=True)
    body = fields.String()
    language_id = fields.Integer()
    distinguished = fields.Boolean()


class GetCommentRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    id = fields.Integer(required=True)


class ListCommentsRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    type_ = fields.Enum(ListingTypeEnum, by_value=True)
    sort = fields.Enum(CommentSortEnum, by_value=True)
    page = fields.Integer()
    limit = fields.Integer()
    community_id = fields.Integer()
    community_name = fields.String()
    post_id = fields.Integer()
    parent_id = fields.Integer()
    person_id = fields.Integer()
    depth_first = fields.Boolean()
    max_depth = fields.Integer()
    liked_only = fields.Boolean()
    saved_only = fields.Boolean()


class LikeCommentRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    comment_id = fields.Integer(required=True)
    score = fields.Integer(required=True)
    private = fields.Boolean()


class SaveCommentRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    comment_id = fields.Integer(required=True)
    save = fields.Boolean(required=True)


class DeleteCommentRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    comment_id = fields.Integer(required=True)
    deleted = fields.Boolean(required=True)


class ReportCommentRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    comment_id = fields.Integer(required=True)
    reason = fields.String(required=True)


class RemoveCommentRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    comment_id = fields.Integer(required=True)
    removed = fields.Boolean(required=True)
    reason = fields.String()


class MarkCommentAsReadRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    comment_reply_id = fields.Integer(required=True)
    read = fields.Boolean(required=True)


class SubscribeCommentRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    comment_id = fields.Integer(required=True)
    subscribe = fields.Boolean(required=True)


# Post/Comment response schemas
class PostResponse(Schema):
    class Meta:
        unknown = EXCLUDE

    post_view = fields.Nested(PostView, required=True)


class CommentResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    comment_view = fields.Nested(CommentView, required=True)


class ListPostsResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    posts = fields.List(fields.Nested(PostView), required=True)
    next_page = fields.String()


class ListCommentsResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    comments = fields.List(fields.Nested(CommentView), required=True)
    next_page = fields.String()


class GetPostResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    post_view = fields.Nested(PostView, required=True)
    community_view = fields.Nested(CommunityView, required=True)
    moderators = fields.List(fields.Nested(CommunityModeratorView), required=True)
    cross_posts = fields.List(fields.Nested(PostView), required=True)


# User request schemas
class LoginRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    username = fields.String(required=True)
    password = fields.String(required=True)


class GetPersonRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    person_id = fields.Integer()
    username = fields.String()
    sort = fields.Enum(SortEnum, by_value=True)
    page = fields.Integer()
    limit = fields.Integer()
    include_content = fields.Boolean()
    saved_only = fields.Boolean()


class BlockPersonRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    person_id = fields.Integer(required=True)
    block = fields.Boolean(required=True)


class SaveUserSettingsRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    show_nsfw = fields.Boolean()
    show_nsfl = fields.Boolean()
    show_read_posts = fields.Boolean()
    bio = fields.String()
    avatar = fields.String()
    cover = fields.String()
    default_sort_type = fields.Enum(SortEnum, by_value=True)
    default_comment_sort_type = fields.Enum(CommentSortEnum, by_value=True)
    default_listing_type = fields.Enum(ListingTypeEnum, by_value=True)
    show_bot_accounts = fields.Boolean()
    show_scores = fields.Boolean()


class GetRepliesRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    sort = fields.Enum(CommentSortEnum, by_value=True)
    page = fields.Integer()
    limit = fields.Integer()
    unread_only = fields.Boolean()


class GetNotificationsRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    status_request = fields.String(required=True)  # All, New, Read
    page = fields.Integer()
    limit = fields.Integer()


class EditNotificationStateRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    notif_id = fields.Integer(required=True)
    read_state = fields.Boolean(required=True)


class SubscribePersonRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    person_id = fields.Integer(required=True)
    subscribe = fields.Boolean(required=True)


class SetPersonFlairRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    community_id = fields.Integer(required=True)
    flair_text = fields.String(required=True)


class VerifyCredentialsRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    username = fields.String(required=True)
    password = fields.String(required=True)


# User response schemas
class LoginResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    jwt = fields.String()


class VerifyCredentialsResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    # Empty response for credential verification


class GetPersonResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    person_view = fields.Nested(PersonView, required=True)
    moderates = fields.List(fields.Nested(CommunityModeratorView), required=True)
    posts = fields.List(fields.Nested(PostView), required=True)
    comments = fields.List(fields.Nested(CommentView), required=True)


class BlockPersonResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    person_view = fields.Nested(PersonView, required=True)
    blocked = fields.Boolean(required=True)


class GetUnreadCountResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    replies = fields.Integer(required=True)
    mentions = fields.Integer(required=True)
    private_messages = fields.Integer(required=True)
    other = fields.Integer(required=True)


class GetRepliesResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    replies = fields.List(fields.Nested(CommentView), required=True)
    next_page = fields.String()


class NotificationsCountResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    new_notifications = fields.Integer(required=True)
    read_notifications = fields.Integer(required=True)
    total_notifications = fields.Integer(required=True)


class NotificationsResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    counts = fields.Nested(NotificationsCountResponse, required=True)
    items = fields.Raw(required=True)  # Complex nested notification items
    status = fields.String(required=True)


class NotificationItemResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    notif_id = fields.Integer(required=True)
    notif_type = fields.Integer(required=True)
    notif_subtype = fields.String(required=True)
    status = fields.String(required=True)
    notif_body = fields.String(required=True)
    # Additional fields depend on notification type - using Raw for flexibility
    author = fields.Raw()
    post = fields.Raw()
    post_id = fields.Integer()
    comment = fields.Raw()
    comment_id = fields.Integer()
    community = fields.Raw()


class PersonResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    person_view = fields.Nested(PersonView, required=True)


class SaveUserSettingsResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    my_user = fields.Nested(PersonView, required=True)


# Private Message schemas
class PrivateMessage(Schema):
    class Meta:
        unknown = EXCLUDE
    
    id = fields.Integer(required=True)
    creator_id = fields.Integer(required=True)
    recipient_id = fields.Integer(required=True)
    content = fields.String(required=True)
    deleted = fields.Boolean(required=True)
    read = fields.Boolean(required=True)
    published = fields.String(required=True)
    updated = fields.String()
    ap_id = fields.Url(required=True)
    local = fields.Boolean(required=True)


class PrivateMessageView(Schema):
    class Meta:
        unknown = EXCLUDE
    
    private_message = fields.Nested(PrivateMessage, required=True)
    creator = fields.Nested(Person, required=True)
    recipient = fields.Nested(Person, required=True)


# Private Message request schemas
class GetPrivateMessagesRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    unread_only = fields.Boolean()
    page = fields.Integer()
    limit = fields.Integer()


class GetPrivateMessageConversationRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    person_id = fields.Integer(required=True)
    page = fields.Integer()
    limit = fields.Integer()


class CreatePrivateMessageRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    content = fields.String(required=True)
    recipient_id = fields.Integer(required=True)


class MarkPrivateMessageAsReadRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    private_message_id = fields.Integer(required=True)
    read = fields.Boolean(required=True)


# Private Message response schemas
class PrivateMessagesResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    private_messages = fields.List(fields.Nested(PrivateMessageView), required=True)
    next_page = fields.String()


class PrivateMessageResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    private_message_view = fields.Nested(PrivateMessageView, required=True)


# Upload response schema (uploads typically return image URLs)
class UploadImageResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    url = fields.Url(required=True)
    filename = fields.String()
    delete_token = fields.String()


# Community moderation schemas
class GetCommunityBansRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    community_id = fields.Integer(required=True)
    page = fields.Integer()
    limit = fields.Integer()


class BanPersonFromCommunityRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    community_id = fields.Integer(required=True)
    user_id = fields.Integer(required=True)
    reason = fields.String(required=True)
    expired_at = fields.String(required=True)


class UnbanPersonFromCommunityRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    community_id = fields.Integer(required=True)
    user_id = fields.Integer(required=True)


class MarkPostAsNsfwRequest(Schema):
    class Meta:
        unknown = EXCLUDE
    
    post_id = fields.Integer(required=True)
    nsfw_status = fields.Boolean(required=True)


class CommunityBanView(Schema):
    class Meta:
        unknown = EXCLUDE
    
    reason = fields.String(required=True)
    expired_at = fields.String()  # datetime as string
    expired = fields.Boolean(required=True)
    community = fields.Nested(CommunityView, required=True)
    banned_user = fields.Nested(PersonView, required=True)
    banned_by = fields.Nested(PersonView, required=True)


class GetCommunityBansResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    items = fields.List(fields.Nested(CommunityBanView), required=True)
    next_page = fields.String()


class BanPersonResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    reason = fields.String(required=True)
    expired_at = fields.String()  # datetime as string
    expired = fields.Boolean(required=True)
    community = fields.Nested(CommunityView, required=True)
    banned_user = fields.Nested(PersonView, required=True)
    banned_by = fields.Nested(PersonView, required=True)


class UserNotificationsCountResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    count = fields.Integer(required=True)


class MarkAllNotificationsReadResponse(Schema):
    class Meta:
        unknown = EXCLUDE
    
    mark_all_notifications_as_read = fields.String(required=True)
