from post import Post

username = input("Enter your username: ")
print(f"Welcome to your profile, {username}!")

all_post_archive = []

user_input = input("Enter a command (new, remove, change user, print, quit): ")

while user_input != "quit":
    if user_input == "new":
        message = input("Enter your post: ")
        new_post = Post(username, message)
        all_post_archive.append(new_post)

    elif user_input == "remove":
        index = int(input("Enter index of post to remove: "))
        if 0 <= index < len(all_post_archive):
            del all_post_archive[index]
            print("Post removed.")
        else:
            print("Invalid index.")

    elif user_input == "change user":
        username = input("Enter new username: ")
        print(f"Username changed to {username}")

    elif user_input == "print":
        if len(all_post_archive) == 0:
            print("No posts yet.")
        else:
            for i, p in enumerate(all_post_archive):
                print(f"{i}: {p}")

    else:
        print("Invalid command.")

    user_input = input("Enter a command (new, remove, change user, print, quit): ")

print("Goodbye!")