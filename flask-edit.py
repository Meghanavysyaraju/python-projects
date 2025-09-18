from flask import Flask, render_template_string, request, redirect, url_for
import json, os

app = Flask(__name__)
FILENAME = "posts.json"

# Load posts from file
def load_posts():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return []

# Save posts to file
def save_posts(posts):
    with open(FILENAME, "w") as f:
        json.dump(posts, f, indent=4)

posts = load_posts()

# Home - show all posts
@app.route("/")
def home():
    template = """
    <h1>My Blog</h1>
    <a href='/add'>➕ Add New Post</a>
    <ul>
    {% for i, post in enumerate(posts) %}
      <li>
        <b>{{ post['title'] }}</b> - {{ post['content'] }}
        (📝 {{ post['author'] }}, {{ post['date'] }})
        <a href="{{ url_for('edit_post', post_id=i) }}">✏️ Edit</a>
        <a href="{{ url_for('delete_post', post_id=i) }}">❌ Delete</a>
      </li>
    {% endfor %}
    </ul>
    """
    return render_template_string(template, posts=posts)

# Add new post
@app.route("/add", methods=["GET", "POST"])
def add_post():
    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]
        author = request.form["author"]
        date = request.form["date"]
        posts.append({"title": title, "content": content, "author": author, "date": date})
        save_posts(posts)
        return redirect("/")
    template = """
    <h1>Add New Post</h1>
    <form method="post">
        Title: <input type="text" name="title"><br><br>
        Content:<br>
        <textarea name="content"></textarea><br><br>
        Author: <input type="text" name="author"><br><br>
        Date: <input type="text" name="date" placeholder="YYYY-MM-DD"><br><br>
        <button type="submit">Add Post</button>
    </form>
    """
    return render_template_string(template)

# Edit post
@app.route("/edit/<int:post_id>", methods=["GET", "POST"])
def edit_post(post_id):
    if post_id >= len(posts):
        return "⚠️ Post not found"
    
    if request.method == "POST":
        posts[post_id]["title"] = request.form["title"]
        posts[post_id]["content"] = request.form["content"]
        posts[post_id]["author"] = request.form["author"]
        posts[post_id]["date"] = request.form["date"]
        save_posts(posts)
        return redirect("/")
    
    post = posts[post_id]
    template = """
    <h1>Edit Post</h1>
    <form method="post">
        Title: <input type="text" name="title" value="{{ post['title'] }}"><br><br>
        Content:<br>
        <textarea name="content">{{ post['content'] }}</textarea><br><br>
        Author: <input type="text" name="author" value="{{ post['author'] }}"><br><br>
        Date: <input type="text" name="date" value="{{ post['date'] }}"><br><br>
        <button type="submit">Update Post</button>
    </form>
    """
    return render_template_string(template, post=post)

# Delete post
@app.route("/delete/<int:post_id>")
def delete_post(post_id):
    try:
        posts.pop(post_id)
        save_posts(posts)
        print(f"✅ Deleted post {post_id}")
    except IndexError:
        print("⚠️ Post not found")
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
