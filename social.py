from itertools import islice

import instaloader

from utils import LookupError


def scrape_instagram(username):
    loader = instaloader.Instaloader(quiet=True, request_timeout=15, max_connection_attempts=1)
    try:
        profile = instaloader.Profile.from_username(loader.context, username)
        data = {
            "username": profile.username,
            "full_name": profile.full_name,
            "bio": profile.biography,
            "followers": profile.followers,
            "following": profile.followees,
            "posts": profile.mediacount,
            "profile_picture": profile.profile_pic_url,
        }
    except instaloader.exceptions.InstaloaderException:
        raise LookupError("Instagram profile lookup failed.") from None

    try:
        data["recent_captions"] = [post.caption for post in islice(profile.get_posts(), 5)]
    except instaloader.exceptions.InstaloaderException:
        return data, ["Instagram captions could not be retrieved."]
    return data, []
