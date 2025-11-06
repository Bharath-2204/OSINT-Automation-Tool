import instaloader

def scrape_instagram(username):
    print(f"Scraping Instagram profile: {username}")
    loader = instaloader.Instaloader()
    try:
        profile = instaloader.Profile.from_username(loader.context, username)
        print("Username:", profile.username)
        print("Full Name:", profile.full_name)
        print("Bio:", profile.biography)
        print("Followers:", profile.followers)
        print("Following:", profile.followees)
        print("Posts:", profile.mediacount)
        print("Profile Pic URL:", profile.profile_pic_url)

        # Example: Print captions of last 5 posts
        for i, post in enumerate(profile.get_posts()):
            if i >= 5:
                break
            print(f"Post {i+1} caption: {post.caption}")
    except Exception as e:
        print(f"Failed to scrape Instagram: {e}")
