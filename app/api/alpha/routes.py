from flask import current_app, jsonify, request
from flask_smorest import abort
from flask_limiter import RateLimitExceeded
from sqlalchemy.orm.exc import NoResultFound

from app import limiter
from app.api.alpha import bp, site_bp, misc_bp, community_bp, post_bp, comment_bp, user_bp, private_message_bp, upload_bp, moderation_bp
from app.api.alpha.utils.community import get_community, get_community_list, post_community_follow, \
    post_community_block, post_community, put_community, put_community_subscribe, post_community_delete, \
    get_community_moderate_bans, put_community_moderate_unban, post_community_moderate_ban, \
    post_community_moderate_post_nsfw, post_community_mod
from app.api.alpha.utils.misc import get_search, get_resolve_object
from app.api.alpha.utils.post import get_post_list, get_post, post_post_like, put_post_save, put_post_subscribe, \
    post_post, put_post, post_post_delete, post_post_report, post_post_lock, post_post_feature, post_post_remove, \
    post_post_mark_as_read
from app.api.alpha.utils.private_message import get_private_message_list, post_private_message, \
    post_private_message_mark_as_read, get_private_message_conversation
from app.api.alpha.utils.reply import get_reply_list, post_reply_like, put_reply_save, put_reply_subscribe, post_reply, \
    put_reply, post_reply_delete, post_reply_report, post_reply_remove, post_reply_mark_as_read, get_reply
from app.api.alpha.utils.site import get_site, post_site_block, get_federated_instances
from app.api.alpha.utils.upload import post_upload_image, post_upload_community_image, post_upload_user_image
from app.api.alpha.utils.user import get_user, post_user_block, get_user_unread_count, get_user_replies, \
    post_user_mark_all_as_read, put_user_subscribe, put_user_save_user_settings, \
    get_user_notifications, put_user_notification_state, get_user_notifications_count, \
    put_user_mark_all_notifications_read, post_user_verify_credentials, post_user_set_flair
from app.constants import *
from app.utils import orjson_response
from app.api.alpha.schema import *


def enable_api():
    return True if current_app.debug or current_app.config['ENABLE_ALPHA_API'] == 'true' else False


def is_trusted_request():
    if current_app.debug:
        return True
    if request.remote_addr in current_app.config['SKIP_RATE_LIMIT_IPS']:
        return True
    return False


# Site
@site_bp.route('/site', methods=['GET'])
@site_bp.doc(summary="Gets the site, and your user data.")
@site_bp.response(200, GetSiteResponse)
@site_bp.alt_response(400, schema=DefaultError)
def get_alpha_site():
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return get_site(auth)
    except Exception as ex:
        return abort(400, message=str(ex))


@site_bp.route('/site/block', methods=['POST'])
@site_bp.doc(summary="Block an instance.")
@site_bp.arguments(BlockInstanceRequest)
@site_bp.response(200, BlockInstanceResponse)
@site_bp.alt_response(400, schema=DefaultError)
def get_alpha_site_block(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_site_block(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


# Misc
@misc_bp.route('/search', methods=['GET'])
@misc_bp.doc(summary="Search PieFed.")
@misc_bp.arguments(SearchRequest, location="query")
@misc_bp.response(200, SearchResponse)
@misc_bp.alt_response(400, schema=DefaultError)
def get_alpha_search(query_args):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return get_search(auth, query_args)
    except Exception as ex:
        return abort(400, message=str(ex))


@misc_bp.route('/resolve_object', methods=['GET'])
@misc_bp.doc(summary="Resolve an object URL.")
@misc_bp.arguments(ResolveObjectRequest, location="query")
@misc_bp.response(200, ResolveObjectResponse)
@misc_bp.alt_response(400, schema=DefaultError)
def get_alpha_resolve_object(query_args):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return get_resolve_object(auth, query_args)
    except Exception as ex:
        return abort(400, message=str(ex))


@misc_bp.route('/federated_instances', methods=['GET'])
@misc_bp.doc(summary="Get federated instances.")
@misc_bp.response(200, GetFederatedInstancesResponse)
@misc_bp.alt_response(400, schema=DefaultError)
def get_alpha_federated_instances():
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        data = {"include_federation_state": False}
        return get_federated_instances(data)
    except Exception as ex:
        return abort(400, message=str(ex))


# Community
@community_bp.route('/community', methods=['GET'])
@community_bp.doc(summary="Get a community by ID or name.")
@community_bp.arguments(GetCommunityRequest, location="query")
@community_bp.response(200, GetCommunityResponse)
@community_bp.alt_response(400, schema=DefaultError)
def get_alpha_community(query_args):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return get_community(auth, query_args)
    except Exception as ex:
        return abort(400, message=str(ex))


@community_bp.route('/community/list', methods=['GET'])
@community_bp.doc(summary="List communities.")
@community_bp.arguments(ListCommunitiesRequest, location="query")
@community_bp.response(200, ListCommunitiesResponse)
@community_bp.alt_response(400, schema=DefaultError)
def get_alpha_community_list(query_args):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return get_community_list(auth, query_args)
    except Exception as ex:
        return abort(400, message=str(ex))


@community_bp.route('/community/follow', methods=['POST'])
@community_bp.doc(summary="Follow or unfollow a community.")
@community_bp.arguments(FollowCommunityRequest)
@community_bp.response(200, CommunityResponse)
@community_bp.alt_response(400, schema=DefaultError)
def post_alpha_community_follow(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_community_follow(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@community_bp.route('/community/block', methods=['POST'])
@community_bp.doc(summary="Block or unblock a community.")
@community_bp.arguments(BlockCommunityRequest)
@community_bp.response(200, BlockCommunityResponse)
@community_bp.alt_response(400, schema=DefaultError)
def post_alpha_community_block(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_community_block(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@community_bp.route('/community', methods=['POST'])
@community_bp.doc(summary="Create a new community.")
@community_bp.arguments(CreateCommunityRequest)
@community_bp.response(200, CommunityResponse)
@community_bp.alt_response(400, schema=DefaultError)
def post_alpha_community(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        with limiter.limit('10/day'):
            auth = request.headers.get('Authorization')
            return post_community(auth, json_data)
    except RateLimitExceeded as ex:
        return abort(429, message=str(ex))
    except Exception as ex:
        return abort(400, message=str(ex))


@community_bp.route('/community', methods=['PUT'])
@community_bp.doc(summary="Edit a community.")
@community_bp.arguments(EditCommunityRequest)
@community_bp.response(200, CommunityResponse)
@community_bp.alt_response(400, schema=DefaultError)
def put_alpha_community(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return put_community(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@community_bp.route('/community/subscribe', methods=['PUT'])
@community_bp.doc(summary="Subscribe to community activity alerts.")
@community_bp.arguments(SubscribeCommunityRequest)
@community_bp.response(200, CommunityResponse)
@community_bp.alt_response(400, schema=DefaultError)
def put_alpha_community_subscribe(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return put_community_subscribe(auth, json_data)
    except NoResultFound:
        return abort(400, message="Community not found")
    except Exception as ex:
        return abort(400, message=str(ex))


@community_bp.route('/community/delete', methods=['POST'])
@community_bp.doc(summary="Delete or restore a community.")
@community_bp.arguments(DeleteCommunityRequest)
@community_bp.response(200, CommunityResponse)
@community_bp.alt_response(400, schema=DefaultError)
def post_alpha_community_delete(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_community_delete(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@community_bp.route('/community/mod', methods=['POST'])
@community_bp.doc(summary="Add or remove community moderator.")
@community_bp.arguments(AddModeratorRequest)
@community_bp.response(200, AddModeratorResponse)
@community_bp.alt_response(400, schema=DefaultError)
def post_alpha_community_mod(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_community_mod(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@moderation_bp.route('/community/moderate/bans', methods=['GET'])
@moderation_bp.doc(summary="Get community bans")
@moderation_bp.arguments(GetCommunityBansRequest, location="query")
@moderation_bp.response(200, GetCommunityBansResponse)
@moderation_bp.alt_response(400, schema=DefaultError)
def get_alpha_community_moderate_bans(query_args):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return get_community_moderate_bans(auth, query_args)
    except Exception as ex:
        return abort(400, message=str(ex))


@moderation_bp.route('/community/moderate/unban', methods=['PUT'])
@moderation_bp.doc(summary="Unban person from community")
@moderation_bp.arguments(BanPersonFromCommunityRequest)
@moderation_bp.response(200, BanPersonResponse)
@moderation_bp.alt_response(400, schema=DefaultError)
def put_alpha_community_moderate_unban(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return put_community_moderate_unban(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@moderation_bp.route('/community/moderate/ban', methods=['POST'])
@moderation_bp.doc(summary="Ban person from community")
@moderation_bp.arguments(BanPersonFromCommunityRequest)
@moderation_bp.response(200, BanPersonResponse)
@moderation_bp.alt_response(400, schema=DefaultError)
def post_alpha_community_moderate_ban(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_community_moderate_ban(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@moderation_bp.route('/community/moderate/post/nsfw', methods=['POST'])
@moderation_bp.doc(summary="Mark post as NSFW")
@moderation_bp.arguments(MarkPostAsNsfwRequest)
@moderation_bp.response(200, PostResponse)
@moderation_bp.alt_response(400, schema=DefaultError)
def post_alpha_community_moderate_post_nsfw(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_community_moderate_post_nsfw(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))

    # Post


@post_bp.route('/post/list', methods=['GET'])
@post_bp.doc(summary="List posts.")
@post_bp.arguments(ListPostsRequest, location="query")
@post_bp.response(200, ListPostsResponse)
@post_bp.alt_response(400, schema=DefaultError)
def get_alpha_post_list(query_args):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return get_post_list(auth, query_args)
    except Exception as ex:
        return abort(400, message=str(ex))


@post_bp.route('/post', methods=['GET'])
@post_bp.doc(summary="Get a post by ID.")
@post_bp.arguments(GetPostRequest, location="query")
@post_bp.response(200, GetPostResponse)
@post_bp.alt_response(400, schema=DefaultError)
def get_alpha_post(query_args):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return get_post(auth, query_args)
    except Exception as ex:
        return abort(400, message=str(ex))


@post_bp.route('/post/like', methods=['POST'])
@post_bp.doc(summary="Like or unlike a post.")
@post_bp.arguments(LikePostRequest)
@post_bp.response(200, PostResponse)
@post_bp.alt_response(400, schema=DefaultError)
def post_alpha_post_like(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_post_like(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@post_bp.route('/post/save', methods=['PUT'])
@post_bp.doc(summary="Save or unsave a post.")
@post_bp.arguments(SavePostRequest)
@post_bp.response(200, PostResponse)
@post_bp.alt_response(400, schema=DefaultError)
def put_alpha_post_save(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return put_post_save(auth, json_data)
    except NoResultFound:
        return abort(400, message="Post not found")
    except Exception as ex:
        return abort(400, message=str(ex))


@post_bp.route('/post/subscribe', methods=['PUT'])
@post_bp.doc(summary="Subscribe to post notifications.")
@post_bp.arguments(SubscribePostRequest)
@post_bp.response(200, PostResponse)
@post_bp.alt_response(400, schema=DefaultError)
def put_alpha_post_subscribe(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return put_post_subscribe(auth, json_data)
    except NoResultFound:
        return abort(400, message="Post not found")
    except Exception as ex:
        return abort(400, message=str(ex))


@post_bp.route('/post', methods=['POST'])
@post_bp.doc(summary="Create a new post.")
@post_bp.arguments(CreatePostRequest)
@post_bp.response(200, PostResponse)
@post_bp.alt_response(400, schema=DefaultError)
def post_alpha_post(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        with limiter.limit('3/minute'):
            auth = request.headers.get('Authorization')
            return post_post(auth, json_data)
    except RateLimitExceeded as ex:
        return abort(429, message=str(ex))
    except Exception as ex:
        return abort(400, message=str(ex))


@post_bp.route('/post', methods=['PUT'])
@post_bp.doc(summary="Edit a post.")
@post_bp.arguments(EditPostRequest)
@post_bp.response(200, PostResponse)
@post_bp.alt_response(400, schema=DefaultError)
def put_alpha_post(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return put_post(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@post_bp.route('/post/delete', methods=['POST'])
@post_bp.doc(summary="Delete or undelete a post.")
@post_bp.arguments(DeletePostRequest)
@post_bp.response(200, PostResponse)
@post_bp.alt_response(400, schema=DefaultError)
def post_alpha_post_delete(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_post_delete(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@post_bp.route('/post/report', methods=['POST'])
@post_bp.doc(summary="Report a post.")
@post_bp.arguments(ReportPostRequest)
@post_bp.response(200, PostResponse)
@post_bp.alt_response(400, schema=DefaultError)
def post_alpha_post_report(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_post_report(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@post_bp.route('/post/lock', methods=['POST'])
@post_bp.doc(summary="Lock or unlock a post.")
@post_bp.arguments(LockPostRequest)
@post_bp.response(200, PostResponse)
@post_bp.alt_response(400, schema=DefaultError)
def post_alpha_post_lock(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_post_lock(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@post_bp.route('/post/feature', methods=['POST'])
@post_bp.doc(summary="Feature or unfeature a post.")
@post_bp.arguments(FeaturePostRequest)
@post_bp.response(200, PostResponse)
@post_bp.alt_response(400, schema=DefaultError)
def post_alpha_post_feature(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_post_feature(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@post_bp.route('/post/remove', methods=['POST'])
@post_bp.doc(summary="Remove or restore a post (moderator action).")
@post_bp.arguments(RemovePostRequest)
@post_bp.response(200, PostResponse)
@post_bp.alt_response(400, schema=DefaultError)
def post_alpha_post_remove(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_post_remove(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@post_bp.route('/post/mark_as_read', methods=['POST'])
@post_bp.doc(summary="Mark post as read or unread.")
@post_bp.arguments(MarkPostAsReadRequest)
@post_bp.response(200, PostResponse)
@post_bp.alt_response(400, schema=DefaultError)
def post_alpha_post_mark_as_read(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_post_mark_as_read(auth, json_data)
    except NoResultFound:
        return abort(400, message="Post not found")
    except Exception as ex:
        return abort(400, message=str(ex))


# Reply
@comment_bp.route('/comment/list', methods=['GET'])
@comment_bp.doc(summary="List comments.")
@comment_bp.arguments(ListCommentsRequest, location="query")
@comment_bp.response(200, ListCommentsResponse)
@comment_bp.alt_response(400, schema=DefaultError)
def get_alpha_comment_list(query_args):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return get_reply_list(auth, query_args)
    except Exception as ex:
        return abort(400, message=str(ex))


@comment_bp.route('/comment/like', methods=['POST'])
@comment_bp.doc(summary="Like or unlike a comment.")
@comment_bp.arguments(LikeCommentRequest)
@comment_bp.response(200, CommentResponse)
@comment_bp.alt_response(400, schema=DefaultError)
def post_alpha_comment_like(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_reply_like(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@comment_bp.route('/comment/save', methods=['PUT'])
@comment_bp.doc(summary="Save or unsave a comment.")
@comment_bp.arguments(SaveCommentRequest)
@comment_bp.response(200, CommentResponse)
@comment_bp.alt_response(400, schema=DefaultError)
def put_alpha_comment_save(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return put_reply_save(auth, json_data)
    except NoResultFound:
        return abort(400, message="Comment not found")
    except Exception as ex:
        return abort(400, message=str(ex))


@comment_bp.route('/comment/subscribe', methods=['PUT'])
@comment_bp.doc(summary="Subscribe to comment notifications.")
@comment_bp.arguments(SubscribeCommentRequest)
@comment_bp.response(200, CommentResponse)
@comment_bp.alt_response(400, schema=DefaultError)
def put_alpha_comment_subscribe(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return put_reply_subscribe(auth, json_data)
    except NoResultFound:
        return abort(400, message="Comment not found")
    except Exception as ex:
        return abort(400, message=str(ex))


@comment_bp.route('/comment', methods=['POST'])
@comment_bp.doc(summary="Create a new comment.")
@comment_bp.arguments(CreateCommentRequest)
@comment_bp.response(200, CommentResponse)
@comment_bp.alt_response(400, schema=DefaultError)
def post_alpha_comment(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        with limiter.limit('3/minute'):
            auth = request.headers.get('Authorization')
            return post_reply(auth, json_data)
    except RateLimitExceeded as ex:
        return abort(429, message=str(ex))
    except Exception as ex:
        return abort(400, message=str(ex))


@comment_bp.route('/comment', methods=['PUT'])
@comment_bp.doc(summary="Edit a comment.")
@comment_bp.arguments(EditCommentRequest)
@comment_bp.response(200, CommentResponse)
@comment_bp.alt_response(400, schema=DefaultError)
def put_alpha_comment(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return put_reply(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@comment_bp.route('/comment/delete', methods=['POST'])
@comment_bp.doc(summary="Delete or undelete a comment.")
@comment_bp.arguments(DeleteCommentRequest)
@comment_bp.response(200, CommentResponse)
@comment_bp.alt_response(400, schema=DefaultError)
def post_alpha_comment_delete(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_reply_delete(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@comment_bp.route('/comment/report', methods=['POST'])
@comment_bp.doc(summary="Report a comment.")
@comment_bp.arguments(ReportCommentRequest)
@comment_bp.response(200, CommentResponse)
@comment_bp.alt_response(400, schema=DefaultError)
def post_alpha_comment_report(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_reply_report(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@comment_bp.route('/comment/remove', methods=['POST'])
@comment_bp.doc(summary="Remove or restore a comment (moderator action).")
@comment_bp.arguments(RemoveCommentRequest)
@comment_bp.response(200, CommentResponse)
@comment_bp.alt_response(400, schema=DefaultError)
def post_alpha_comment_remove(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_reply_remove(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@comment_bp.route('/comment/mark_as_read', methods=['POST'])
@comment_bp.doc(summary="Mark comment as read or unread.")
@comment_bp.arguments(MarkCommentAsReadRequest)
@comment_bp.response(200, CommentResponse)
@comment_bp.alt_response(400, schema=DefaultError)
def post_alpha_comment_mark_as_read(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_reply_mark_as_read(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@comment_bp.route('/comment', methods=['GET'])
@comment_bp.doc(summary="Get a comment by ID.")
@comment_bp.arguments(GetCommentRequest, location="query")
@comment_bp.response(200, CommentResponse)
@comment_bp.alt_response(400, schema=DefaultError)
def get_alpha_comment(query_args):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return get_reply(auth, query_args)
    except Exception as ex:
        return abort(400, message=str(ex))


@private_message_bp.route('/private_message/list', methods=['GET'])
@private_message_bp.doc(summary="Get private messages list.")
@private_message_bp.arguments(GetPrivateMessagesRequest, location="query")
@private_message_bp.response(200, PrivateMessagesResponse)
@private_message_bp.alt_response(400, schema=DefaultError)
def get_alpha_private_message_list(query_args):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return get_private_message_list(auth, query_args)
    except Exception as ex:
        return abort(400, message=str(ex))


@private_message_bp.route('/private_message/conversation', methods=['GET'])
@private_message_bp.doc(summary="Get private message conversation.")
@private_message_bp.arguments(GetPrivateMessageConversationRequest, location="query")
@private_message_bp.response(200, PrivateMessagesResponse)
@private_message_bp.alt_response(400, schema=DefaultError)
def get_alpha_private_message_conversation(query_args):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return get_private_message_conversation(auth, query_args)
    except NoResultFound:
        return abort(400, message="Person not found")
    except Exception as ex:
        return abort(400, message=str(ex))


@private_message_bp.route('/private_message', methods=['POST'])
@private_message_bp.doc(summary="Create a private message.")
@private_message_bp.arguments(CreatePrivateMessageRequest)
@private_message_bp.response(200, PrivateMessageResponse)
@private_message_bp.alt_response(400, schema=DefaultError)
def post_alpha_private_message(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        with limiter.limit('3/minute'):
            auth = request.headers.get('Authorization')
            return post_private_message(auth, json_data)
    except NoResultFound:
        return abort(400, message="Recipient not found")
    except RateLimitExceeded as ex:
        return abort(429, message=str(ex))
    except Exception as ex:
        return abort(400, message=str(ex))


@private_message_bp.route('/private_message/mark_as_read', methods=['POST'])
@private_message_bp.doc(summary="Mark private message as read.")
@private_message_bp.arguments(MarkPrivateMessageAsReadRequest)
@private_message_bp.response(200, PrivateMessageResponse)
@private_message_bp.alt_response(400, schema=DefaultError)
def post_alpha_private_message_mark_as_read(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_private_message_mark_as_read(auth, json_data)
    except NoResultFound:
        return abort(400, message="Message not found")
    except Exception as ex:
        return abort(400, message=str(ex))


# User
@user_bp.route('/user', methods=['GET'])
@user_bp.doc(summary="Get user profile.")
@user_bp.arguments(GetPersonRequest, location="query")
@user_bp.response(200, GetPersonResponse)
@user_bp.alt_response(400, schema=DefaultError)
def get_alpha_user(query_args):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return get_user(auth, query_args)
    except NoResultFound:
        return abort(400, message="User not found")
    except Exception as ex:
        return abort(400, message=str(ex))


@user_bp.route('/user/login', methods=['POST'])
@user_bp.doc(summary="User login.")
@user_bp.arguments(LoginRequest)
@user_bp.response(200, LoginResponse)
@user_bp.alt_response(400, schema=DefaultError)
def post_alpha_user_login(json_data):
    from app.shared.auth import log_user_in
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        with limiter.limit('20/hour', exempt_when=is_trusted_request):
            return log_user_in(json_data, SRC_API)
    except RateLimitExceeded as ex:
        return abort(429, message=str(ex))
    except Exception as ex:
        return abort(400, message=str(ex))


@user_bp.route('/user/unread_count', methods=['GET'])
@user_bp.doc(summary="Get unread count for user.")
@user_bp.response(200, GetUnreadCountResponse)
@user_bp.alt_response(400, schema=DefaultError)
def get_alpha_user_unread_count():
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return get_user_unread_count(auth)
    except Exception as ex:
        return abort(400, message=str(ex))


@user_bp.route('/user/replies', methods=['GET'])
@user_bp.doc(summary="Get user replies.")
@user_bp.arguments(GetRepliesRequest, location="query")
@user_bp.response(200, GetRepliesResponse)
@user_bp.alt_response(400, schema=DefaultError)
def get_alpha_user_replies(query_args):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return get_user_replies(auth, query_args)
    except Exception as ex:
        return abort(400, message=str(ex))


@user_bp.route('/user/mentions', methods=['GET'])
@user_bp.doc(summary="Get user mentions.")
@user_bp.arguments(GetRepliesRequest, location="query")
@user_bp.response(200, GetRepliesResponse)
@user_bp.alt_response(400, schema=DefaultError)
def get_alpha_user_mentions(query_args):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return get_user_replies(auth, query_args, mentions=True)
    except Exception as ex:
        return abort(400, message=str(ex))


@user_bp.route('/user/block', methods=['POST'])
@user_bp.doc(summary="Block or unblock a user.")
@user_bp.arguments(BlockPersonRequest)
@user_bp.response(200, BlockPersonResponse)
@user_bp.alt_response(400, schema=DefaultError)
def post_alpha_user_block(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_user_block(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@user_bp.route('/user/mark_all_as_read', methods=['POST'])
@user_bp.doc(summary="Mark all user messages as read.")
@user_bp.response(200, GetRepliesResponse)
@user_bp.alt_response(400, schema=DefaultError)
def post_alpha_user_mark_all_as_read():
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_user_mark_all_as_read(auth)
    except Exception as ex:
        return abort(400, message=str(ex))


@user_bp.route('/user/subscribe', methods=['PUT'])
@user_bp.doc(summary="Subscribe to user.")
@user_bp.arguments(SubscribePersonRequest)
@user_bp.response(200, PersonResponse)
@user_bp.alt_response(400, schema=DefaultError)
def put_alpha_user_subscribe(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return put_user_subscribe(auth, json_data)
    except NoResultFound:
        return abort(400, message="User not found")
    except Exception as ex:
        return abort(400, message=str(ex))


@user_bp.route('/user/save_user_settings', methods=['PUT'])
@user_bp.doc(summary="Save user settings (hide_nsfw, about, avatar, etc).")
@user_bp.arguments(SaveUserSettingsRequest)
@user_bp.response(200, SaveUserSettingsResponse)
@user_bp.alt_response(400, schema=DefaultError)
def put_alpha_user_save_user_settings(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return put_user_save_user_settings(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@user_bp.route('/user/notifications', methods=['GET'])
@user_bp.doc(summary="Get user notifications.")
@user_bp.arguments(GetNotificationsRequest, location="query")
@user_bp.response(200, NotificationsResponse)
@user_bp.alt_response(400, schema=DefaultError)
def get_alpha_user_notifications(query_args):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        # Map query args to expected format
        data = {}
        data['status_request'] = query_args.get('status', 'All')
        data['page'] = str(query_args.get('page', 1))
        return get_user_notifications(auth, data)
    except Exception as ex:
        return abort(400, message=str(ex))


@user_bp.route('/user/notification_state', methods=['PUT'])
@user_bp.doc(summary="Update notification read state.")
@user_bp.arguments(EditNotificationStateRequest)
@user_bp.response(200, NotificationItemResponse)
@user_bp.alt_response(400, schema=DefaultError)
def put_alpha_user_notification_state(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return put_user_notification_state(auth, json_data)
    except NoResultFound:
        return abort(400, message="Notification not found")
    except Exception as ex:
        return abort(400, message=str(ex))


@user_bp.route('/user/notifications_count', methods=['GET'])
@user_bp.doc(summary="Get user notifications count")
@user_bp.response(200, UserNotificationsCountResponse)
@user_bp.alt_response(400, schema=DefaultError)
def get_alpha_user_notifications_count():
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return get_user_notifications_count(auth)
    except Exception as ex:
        return abort(400, message=str(ex))


@user_bp.route('/user/mark_all_notifications_read', methods=['PUT'])
@user_bp.doc(summary="Mark all notifications as read")
@user_bp.response(200, MarkAllNotificationsReadResponse)
@user_bp.alt_response(400, schema=DefaultError)
def put_alpha_user_notifications_read():
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return put_user_mark_all_notifications_read(auth)
    except Exception as ex:
        return abort(400, message=str(ex))


@user_bp.route('/user/verify_credentials', methods=['POST'])
@user_bp.doc(summary="Verify user credentials.")
@user_bp.arguments(LoginRequest)
@user_bp.response(200, VerifyCredentialsResponse)
@user_bp.alt_response(400, schema=DefaultError)
def post_alpha_user_verify_credentials(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        with limiter.limit('6/hour', exempt_when=is_trusted_request):
            return post_user_verify_credentials(json_data)
    except RateLimitExceeded as ex:
        return abort(429, message=str(ex))
    except NoResultFound:
        return abort(400, message="Bad credentials")
    except Exception as ex:
        return abort(400, message=str(ex))


@user_bp.route('/user/set_flair', methods=['POST'])
@user_bp.doc(summary="Set user flair.")
@user_bp.arguments(SetPersonFlairRequest)
@user_bp.response(200, PersonResponse)
@user_bp.alt_response(400, schema=DefaultError)
def post_alpha_user_set_flair(json_data):
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        auth = request.headers.get('Authorization')
        return post_user_set_flair(auth, json_data)
    except Exception as ex:
        return abort(400, message=str(ex))


@upload_bp.route('/upload/image', methods=['POST'])
@upload_bp.doc(summary="Upload an image file.")
@upload_bp.response(200, UploadImageResponse)
@upload_bp.alt_response(400, schema=DefaultError)
def post_alpha_upload_image():
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        with limiter.limit('15/hour'):
            auth = request.headers.get('Authorization')
            image_file = request.files['file']
            return post_upload_image(auth, image_file)
    except RateLimitExceeded as ex:
        return abort(429, message=str(ex))
    except Exception as ex:
        return abort(400, message=str(ex))


@upload_bp.route('/upload/community_image', methods=['POST'])
@upload_bp.doc(summary="Upload a community image.")
@upload_bp.response(200, UploadImageResponse)
@upload_bp.alt_response(400, schema=DefaultError)
def post_alpha_upload_community_image():
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        with limiter.limit('20/day'):
            auth = request.headers.get('Authorization')
            image_file = request.files['file']
            return post_upload_community_image(auth, image_file)
    except RateLimitExceeded as ex:
        return abort(429, message=str(ex))
    except Exception as ex:
        return abort(400, message=str(ex))


@upload_bp.route('/upload/user_image', methods=['POST'])
@upload_bp.doc(summary="Upload a user image.")
@upload_bp.response(200, UploadImageResponse)
@upload_bp.alt_response(400, schema=DefaultError)
def post_alpha_upload_user_image():
    if not enable_api():
        return abort(400, message="alpha api is not enabled")
    try:
        with limiter.limit('20/day'):
            auth = request.headers.get('Authorization')
            image_file = request.files['file']
            return post_upload_user_image(auth, image_file)
    except RateLimitExceeded as ex:
        return abort(429, message=str(ex))
    except Exception as ex:
        return abort(400, message=str(ex))


# Not yet implemented. Copied from lemmy's V3 api, so some aren't needed, and some need changing

# Site - not yet implemented
@bp.route('/api/alpha/site', methods=['POST'])  # Create New Site. No plans to implement
@bp.route('/api/alpha/site', methods=['PUT'])  # Edit Site. Not available in app
def alpha_site():
    return jsonify({"error": "not_yet_implemented"}), 400


# Miscellaneous - not yet implemented
@bp.route('/api/alpha/modlog', methods=['GET'])  # Get Modlog. Not usually public
def alpha_miscellaneous():
    return jsonify({"error": "not_yet_implemented"}), 400


# Community - not yet implemented
# @bp.route('/api/alpha/community', methods=['POST'])                               # (none
# @bp.route('/api/alpha/community', methods=['PUT'])                                #  of
@bp.route('/api/alpha/community/hide', methods=['PUT'])  # these
# @bp.route('/api/alpha/community/delete', methods=['POST'])                        #  are
@bp.route('/api/alpha/community/remove', methods=['POST'])  # available
@bp.route('/api/alpha/community/transfer', methods=['POST'])  # in
@bp.route('/api/alpha/community/ban_user', methods=['POST'])  # the app)
def alpha_community():
    return jsonify({"error": "not_yet_implemented"}), 400


# Post - not yet implemented
@bp.route('/api/alpha/post/report/resolve', methods=['PUT'])  # Stage 2
@bp.route('/api/alpha/post/report/list', methods=['GET'])  # Stage 2
@bp.route('/api/alpha/post/site_metadata', methods=['GET'])  # Not available in app
def alpha_post():
    return jsonify({"error": "not_yet_implemented"}), 400


# Reply - not yet implemented
@bp.route('/api/alpha/comment/distinguish', methods=['POST'])  # Not really used
@bp.route('/api/alpha/comment/report/resolve', methods=['PUT'])  # Stage 2
@bp.route('/api/alpha/comment/report/list', methods=['GET'])  # Stage 2
def alpha_reply():
    return jsonify({"error": "not_yet_implemented"}), 400


# Chat - not yet implemented
@bp.route('/api/alpha/private_message', methods=['PUT'])  # Not available in app
@bp.route('/api/alpha/private_message/delete', methods=['POST'])  # Not available in app
@bp.route('/api/alpha/private_message/report', methods=['POST'])  # Not available in app
@bp.route('/api/alpha/private_message/report/resolve', methods=['PUT'])  # Stage 2
@bp.route('/api/alpha/private_message/report/list', methods=['GET'])  # Stage 2
def alpha_chat():
    return jsonify({"error": "not_yet_implemented"}), 400


# User - not yet implemented
@bp.route('/api/alpha/user/register', methods=['POST'])  # Not available in app
@bp.route('/api/alpha/user/get_captcha', methods=['GET'])  # Not available in app
@bp.route('/api/alpha/user/mention/mark_as_read',
          methods=['POST'])  # No DB support / Not available in app (using mark_all instead)
@bp.route('/api/alpha/user/ban', methods=['POST'])  # Admin function. No plans to implement
@bp.route('/api/alpha/user/banned', methods=['GET'])  # Admin function. No plans to implement
@bp.route('/api/alpha/user/delete_account', methods=['POST'])  # Not available in app
@bp.route('/api/alpha/user/password_reset', methods=['POST'])  # Not available in app
@bp.route('/api/alpha/user/password_change', methods=['POST'])  # Not available in app
@bp.route('/api/alpha/user/change_password', methods=['PUT'])  # Stage 2
@bp.route('/api/alpha/user/report_count', methods=['GET'])  # Stage 2
@bp.route('/api/alpha/user/verify_email', methods=['POST'])  # Admin function. No plans to implement
@bp.route('/api/alpha/user/leave_admin', methods=['POST'])  # Admin function. No plans to implement
@bp.route('/api/alpha/user/totp/generate', methods=['POST'])  # Not available in app
@bp.route('/api/alpha/user/totp/update', methods=['POST'])  # Not available in app
@bp.route('/api/alpha/user/export_settings', methods=['GET'])  # Not available in app
@bp.route('/api/alpha/user/import_settings', methods=['POST'])  # Not available in app
@bp.route('/api/alpha/user/list_logins', methods=['GET'])  # Not available in app
@bp.route('/api/alpha/user/validate_auth', methods=['GET'])  # Not available in app
@bp.route('/api/alpha/user/logout', methods=['POST'])  # Stage 2
def alpha_user():
    return jsonify({"error": "not_yet_implemented"}), 400

@bp.route('/api/alpha/user/mention', methods=['GET'])
def alpha_user_mention():
    return jsonify({"error": "renamed to user/mentions"}), 400


# Admin - not yet implemented
@bp.route('/api/alpha/admin/add', methods=['POST'])
@bp.route('/api/alpha/admin/registration_application/count', methods=['GET'])  # (no
@bp.route('/api/alpha/admin/registration_application/list', methods=['GET'])  # plans
@bp.route('/api/alpha/admin/registration_application/approve', methods=['PUT'])  # to
@bp.route('/api/alpha/admin/purge/person', methods=['POST'])  # implement
@bp.route('/api/alpha/admin/purge/community', methods=['POST'])  # any
@bp.route('/api/alpha/admin/purge/post', methods=['POST'])  # endpoints
@bp.route('/api/alpha/admin/purge/comment', methods=['POST'])  # for
@bp.route('/api/alpha/post/like/list', methods=['GET'])  # admin
@bp.route('/api/alpha/comment/like/list', methods=['GET'])  # use)
def alpha_admin():
    return jsonify({"error": "not_yet_implemented"}), 400


# CustomEmoji - not yet implemented
@bp.route('/api/alpha/custom_emoji', methods=['PUT'])  # (doesn't
@bp.route('/api/alpha/custom_emoji', methods=['POST'])  # seem
@bp.route('/api/alpha/custom_emoji/delete', methods=['POST'])  # important)
def alpha_emoji():
    return jsonify({"error": "not_yet_implemented"}), 400
