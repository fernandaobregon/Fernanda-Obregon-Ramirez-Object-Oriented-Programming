class USER:
    def __init__(self, name, age, email, password):
        self.name = name
        self.age = age
        self.email = email
        self.password = password
        self.posts = []
        self.comments = []
        self.messages = []

    def history_navigation(self):
        return {
            "posts": self.posts,
            "comments": self.comments,
            "messages": self.messages,
        }

    def create_post(self, title, content, reactions=None):
        post = POST(title, content, self, reactions or [])
        self.posts.append(post)
        return post

    def create_comment(self, content, post):
        comment = COMMENTS(self, content, post)
        self.comments.append(comment)
        return comment

    def send_message(self, content, receiver):
        message = MESSAGE(self, receiver, content)
        self.messages.append(message)
        receiver.messages.append(message)
        return message

class POST:
    def __init__(self, title, content, author, reactions):
        self.title = title
        self.content = content
        self.author = author
        self.reactions = reactions 

    def show_post(self):
        print(f"{self.title}: {self.content}")

class COMMENTS:
    def __init__(self, author, content, post):
        self.author = author
        self.content = content
        self.post = post

    def show_comment(self):
        print(f"Comment by {self.author.name}: {self.content}")

class MESSAGE:
    def __init__(self, sender, receiver, content):
        self.sender = sender
        self.receiver = receiver
        self.content = content

    def show_message(self):
        print(f"Message from {self.sender.name} to {self.receiver.name}: {self.content}")

user1 = USER("Fer", 19, "fer@example.com", "password1")
user2 = USER("Maria", 20, "maria@example.com", "password2")

class Student:
    def __init__(self, name):
        self.name = name

    def enroll(self, course):
        self.course = course
    def show_course(self):
        print(f"{self.name} is enrolled in {self.course.name}")

class Course:
    def __init__(self, name):
        self.name = name

    def show(self):
        print(f"Course: {self.name}")

# Instances
student = Student("Carlos")
course = Course("Python Programming")

# Creating a relationship
student.enroll(course)

# Use the Relationship
student.show_course()