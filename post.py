class Post:
    post_id = 0  # class variable

    def __init__(self, user_name, message):
        self.user_name = user_name
        self.message = message
        Post.post_id += 1
        self.post_id = Post.post_id

    def __str__(self):
        return f"User: {self.user_name} | Post #{self.post_id}: {self.message}"

    def set_message(self, msg):
        self.message = msg

    def get_user_name(self):
        return self.user_name

    def get_post_id(self):
        return self.post_id



